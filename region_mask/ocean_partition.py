"""Topology-preserving ocean labelling and explicit regional boundary corrections.

The detailed water polygon defines the footprint; coarse marine polygons only
provide labels. Gap separators inferred from sampled coastlines are approximate,
not new authoritative hydrographic boundaries. See docs/ocean_method.rst.
"""

from dataclasses import dataclass
import logging

import geopandas as gpd
import numpy as np
from pyproj import CRS, Transformer
import shapely
from shapely.geometry import LineString, MultiPoint, Point, Polygon, box
from shapely.ops import split, transform


@dataclass(frozen=True)
class BoundaryConvention:
    """Explicit local boundary override applied before and after gap inference."""
    name: str
    window: tuple[float, float, float, float]
    label_points: dict[str, tuple[float, float]]
    line: tuple[tuple[float, float], ...] | None = None
    rationale: str = ""

    @property
    def labels(self):
        return tuple(self.label_points)


# WGS84 approximations of the named capes in IHO S-23 (1953), Mediterranean
# western limit. The line is extended into land; no finite-width buffer removes water.
# Source: https://iho.int/uploads/user/pubs/standards/s-23/S-23_Ed3_1953_EN.pdf
GIBRALTAR_CAPES = ((-6.035, 36.183), (-5.922, 35.790))
GIBRALTAR_WINDOW = (-6.3, 35.6, -5.1, 36.4)

GIBRALTAR_CONVENTION = BoundaryConvention(
    name="Gibraltar",
    window=GIBRALTAR_WINDOW,
    line=GIBRALTAR_CAPES,
    label_points={
        "North Atlantic Ocean": (-6.2, 36.0),
        "Mediterranean Region": (-5.3, 36.0),
    },
    rationale="IHO S-23 (1953) western Mediterranean limit between Cape Trafalgar and Cape Spartel.",
)

# Local straight-line corrections for coarse Natural Earth coastal overshoots.
# Each cut snaps onto the existing open-sea Natural Earth boundary vertices at the
# window edges so open-ocean limits remain continuous outside the local window.
BOUNDARY_CONVENTIONS = (
    GIBRALTAR_CONVENTION,
    BoundaryConvention(
        name="Shetland",
        window=(-1.563542, 60.35, -1.004739, 60.58),
        line=((-1.563542, 60.504963), (-1.004739, 60.548888)),
        label_points={
            "Arctic Ocean": (-1.30, 60.56),
            "North Atlantic Ocean": (-1.30, 60.40),
        },
        rationale=(
            "Connects Natural Earth's existing west and east Norwegian Sea / North Atlantic "
            "open-sea boundaries straight across Shetland, removing the coarse diagonal dip "
            "into Mainland Shetland's eastern voes."
        ),
    ),
    BoundaryConvention(
        name="Sunda Strait",
        window=(105.130203, -6.78, 105.35, -6.51),
        line=(
            (105.130203, -6.606056),
            (105.17, -6.578),
            (105.22, -6.555),
            (105.23, -6.61),
            (105.205, -6.668),
            (105.27681, -6.726721),
            (105.35, -6.78),
        ),
        label_points={
            "South China and Easter Archipelagic Seas": (105.30, -6.55),
            "Indian Ocean": (105.16, -6.74),
        },
        rationale=(
            "Routes Natural Earth's Sumatra-to-Panaitan boundary along Panaitan Island's "
            "land spine and straight across Panaitan Strait into Java (Ujung Kulon), "
            "removing coarse Indian Ocean slivers around Panaitan's north/east shores "
            "while keeping Panaitan's southwest-facing bay in Indian Ocean."
        ),
    ),
    BoundaryConvention(
        name="SW Sumbawa",
        window=(116.82, -9.12, 117.02, -9.02),
        line=None,
        label_points={
            "Indian Ocean": (116.92, -9.08),
        },
        rationale=(
            "Terminates the Bali Sea / Indian Ocean line at Sumbawa's SW cape (~116.82 E), "
            "removing the detached Bali Sea slivers along Sumbawa's south coast."
        ),
    ),
    BoundaryConvention(
        name="Talaud Islands",
        window=(126.645531, 3.80, 126.939828, 4.35),
        line=(
            (126.645531, 4.003735),
            (126.75, 4.07),
            (126.82, 4.25),
            (126.90, 4.28),
            (126.939828, 4.279946),
        ),
        label_points={
            "North Pacific Ocean": (126.75, 4.32),
            "South China and Easter Archipelagic Seas": (126.85, 3.90),
        },
        rationale=(
            "Follows the IHO S-23 (1953) Molucca Sea / Philippine Sea alignment through "
            "Salebabu and Karakelong while connecting cleanly to Natural Earth's SW and SE "
            "open-sea lines, removing coarse coastal slivers on both sides."
        ),
    ),
    BoundaryConvention(
        name="West Papua (Adi Island)",
        window=(133.31, -4.26346, 133.55, -3.70),
        line=(
            (133.519427, -4.26346),
            (133.535343, -4.215815),
            (133.437713, -3.874687),
            (133.40, -3.86),
            (133.31, -3.70),
        ),
        label_points={
            "South China and Easter Archipelagic Seas": (133.35, -4.22),
            "Indian Ocean": (133.50, -3.80),
        },
        rationale=(
            "Connects Natural Earth's Ceram Sea / Arafura Sea line cleanly across Adi "
            "Island to the Bomberai headland, removing both the north-bay Ceram Sea "
            "overshoot and the coarse Arafura Sea slivers wrapped around NW Adi Island."
        ),
    ),
    BoundaryConvention(
        name="Tasmania South East Cape",
        window=(146.30, -43.75, 146.95, -43.45),
        line=((146.9167, -43.75), (146.9167, -43.59), (146.85, -43.59), (146.85, -43.45)),
        label_points={
            "Indian Ocean": (146.50, -43.65),
            "South Pacific Ocean": (146.93, -43.55),
        },
        rationale=(
            "Enforces the IHO S-23 (1953) 146 deg 55 min E (146.9167 E) South East Cape "
            "meridian consistently against coarse Tasman Sea overshoot west of the cape, "
            "while keeping east-facing Recherche Bay in South Pacific Ocean."
        ),
    ),
)

GAP_SAMPLE_METRES = 500.0
AREA_TOLERANCE_DEG2 = 1e-9  # Numerical topology check, not a minimum feature size.


def polygonal(geometry):
    """Repair invalid input, retaining every polygon and hole, without buffering."""
    if geometry is None or geometry.is_empty:
        return Polygon()
    geometry = shapely.make_valid(geometry)
    if geometry.geom_type == "Polygon":
        return geometry
    if geometry.geom_type not in ("MultiPolygon", "GeometryCollection"):
        return Polygon()
    parts = []
    for part in geometry.geoms:
        if part.geom_type in ("Polygon", "MultiPolygon", "GeometryCollection"):
            cleaned = polygonal(part)
            if not cleaned.is_empty:
                parts.append(cleaned)
    return shapely.union_all(parts) if parts else Polygon()


def ocean_domain(ocean, countries=None):
    """Use repaired detailed ocean; optionally remove overlap with country land.

    Never replace this by world-minus-countries: that floods islands absent from
    admin-0. Countries themselves are not edited. Inputs must be EPSG:4326.
    """
    if ocean.crs is None or ocean.crs.to_epsg() != 4326:
        raise ValueError("Ocean domain requires EPSG:4326")
    water = polygonal(shapely.union_all([polygonal(g) for g in ocean.geometry]))
    if countries is not None:
        if countries.crs != ocean.crs:
            raise ValueError("Countries and ocean CRS must match")
        land = shapely.union_all([polygonal(g) for g in countries.geometry])
        overlap = water.intersection(land).area
        logging.info("Removing country/ocean overlap: %.12g square degrees", overlap)
        water = polygonal(water.difference(land))
    return water


def _extend_polyline(coords, window):
    """Extend first and last polyline rays past the window so split() crosses cleanly."""
    pts = [np.asarray(p, dtype=float) for p in coords]
    if len(pts) < 2:
        raise ValueError("Boundary cut line requires at least two points")
    span = max(window[2] - window[0], window[3] - window[1], 1.0) * 5.0
    d_start = pts[0] - pts[1]
    d_end = pts[-1] - pts[-2]
    n_start = float(np.linalg.norm(d_start))
    n_end = float(np.linalg.norm(d_end))
    if n_start == 0 or n_end == 0:
        raise ValueError("Boundary cut line has zero-length end segment")
    extended = [pts[0] + (span / n_start) * d_start, *pts, pts[-1] + (span / n_end) * d_end]
    return LineString([tuple(p) for p in extended])


def apply_boundary_convention(regions, water, convention):
    """Replace all labels inside a local window using an explicit line or single-label rule."""
    if not set(convention.labels).issubset(regions):
        return regions
    window = box(*convention.window)
    result = {name: polygonal(g.difference(window)) for name, g in regions.items()}
    if convention.line is None:
        if len(convention.labels) != 1:
            raise ValueError(f"{convention.name}: single-label override requires exactly one label")
        label = convention.labels[0]
        result[label] = polygonal(result[label].union(water.intersection(window)))
        return result
    cutter = _extend_polyline(convention.line, convention.window)
    halves = list(split(window, cutter).geoms)
    if len(halves) != len(convention.label_points):
        raise ValueError(
            f"{convention.name}: separator must split its window into {len(convention.label_points)} parts, "
            f"got {len(halves)}"
        )
    assigned = set()
    for half in halves:
        matches = [
            name for name, xy in convention.label_points.items()
            if half.contains(Point(xy))
        ]
        if len(matches) != 1:
            raise ValueError(
                f"{convention.name}: expected exactly one label point in each window half, got {matches}"
            )
        label = matches[0]
        assigned.add(label)
        result[label] = polygonal(result[label].union(water.intersection(half)))
    if assigned != set(convention.labels):
        raise ValueError(f"{convention.name}: not all labels were assigned ({assigned})")
    return result


def apply_boundary_conventions(regions, water, conventions=BOUNDARY_CONVENTIONS):
    """Apply a sequence of explicit local boundary conventions."""
    result = regions
    for convention in conventions:
        result = apply_boundary_convention(result, water, convention)
    return result


def apply_gibraltar(regions, water):
    """Replace all labels inside the local Gibraltar strait window with a coast-to-coast cut."""
    return apply_boundary_convention(regions, water, GIBRALTAR_CONVENTION)


def _gap_pieces(gap, seeds, sample_metres):
    """Partition an ambiguous gap using locally projected sampled-boundary Voronoi.

    Inverse-project separators, then clip against the ORIGINAL water geometry;
    the high-resolution coastline is never round-tripped through a projection.
    """
    names = sorted(seeds)
    if len(names) == 1:
        return {names[0]: gap}
    center = gap.representative_point()
    crs = CRS.from_proj4(f"+proj=aeqd +lat_0={center.y} +lon_0={center.x} +datum=WGS84 +units=m")
    forward = Transformer.from_crs(4326, crs, always_xy=True).transform
    backward = Transformer.from_crs(crs, 4326, always_xy=True, force_over=True).transform
    bounds = gap.bounds
    margin = max(0.02, bounds[2] - bounds[0], bounds[3] - bounds[1],
                 2 * max(gap.distance(seed) for seed in seeds.values()))
    window = box(bounds[0] - margin, max(-90, bounds[1] - margin),
                 bounds[2] + margin, min(90, bounds[3] + margin))
    points, owners = [], []
    clipped_seeds = {name: polygonal(seeds[name].intersection(window)) for name in names}
    for name in names:
        other_seeds = shapely.union_all([clipped_seeds[o] for o in names if o != name])
        # Exclude shared inter-seed seams so Voronoi separates open gap-facing boundaries
        # symmetrically instead of letting shared-edge tie-breaking bias toward names[0].
        edge = seeds[name].boundary.intersection(window).difference(other_seeds)
        if edge.is_empty:
            edge = seeds[name].boundary.intersection(window)
        if edge.is_empty:
            continue
        edge_m = transform(forward, edge)
        coords = shapely.get_coordinates(shapely.segmentize(edge_m, sample_metres))
        for xy in coords:
            # Millimetre quantization only for Voronoi sites avoids near-duplicate
            # projected vertices destabilizing GEOS; coastline coordinates are untouched.
            points.append(tuple(np.round(xy, 3)))
            owners.append(name)
        # Ensure short non-shared segments whose endpoints meet another seed still
        # contribute an exclusive interior site.
        for part in shapely.get_parts(edge_m):
            if part.geom_type in ("LineString", "LinearRing") and part.length > 0:
                mid = part.interpolate(0.5, normalized=True)
                points.append((round(mid.x, 3), round(mid.y, 3)))
                owners.append(name)
    # Drop coincident multi-owner vertices (e.g. triple junctions) so ownership is
    # strictly symmetric and independent of alphabetical label order.
    owners_by_xy = {}
    for xy, name in zip(points, owners):
        owners_by_xy.setdefault(xy, set()).add(name)
    unique = {xy: next(iter(group)) for xy, group in owners_by_xy.items() if len(group) == 1}
    if len(set(unique.values())) < 2:
        raise ValueError("Insufficient distinct marine-boundary samples for an ambiguous gap")
    points = sorted(unique)
    extent = transform(forward, window).envelope
    cells = shapely.voronoi_polygons(MultiPoint(points), extend_to=extent, ordered=True)
    by_name = {name: [] for name in names}
    for xy, cell in zip(points, cells.geoms):
        by_name[unique[xy]].append(polygonal(cell))
    remaining = gap
    result = {}
    for name in names[:-1]:
        projected = shapely.union_all(by_name[name])
        separator = polygonal(transform(backward, shapely.segmentize(projected, sample_metres)))
        piece = polygonal(remaining.intersection(separator))
        result[name] = piece
        remaining = polygonal(remaining.difference(piece))
    result[names[-1]] = remaining
    return result


def partition_ocean(water, marine, *, sample_metres=GAP_SAMPLE_METRES, gibraltar=True, conventions=None):
    """Return a complete non-overlapping partition using ``parent_reg`` labels.

    Unmapped labels and cross-group coarse overlaps are rejected, not silently
    assigned to an 'Other' region. Isolated gaps use local nearest seed evidence.
    """
    if sample_metres <= 0 or not np.isfinite(sample_metres):
        raise ValueError("sample_metres must be positive and finite")
    if marine.crs is None or marine.crs.to_epsg() != 4326:
        raise ValueError("Marine labels require EPSG:4326")
    if marine.parent_reg.isna().any():
        raise ValueError("All marine polygons must have a mapped parent_reg")
    active_conventions = (
        tuple(conventions) if conventions is not None
        else (BOUNDARY_CONVENTIONS if gibraltar else ())
    )
    grouped = marine.copy()
    grouped.geometry = grouped.geometry.map(polygonal)
    grouped = grouped.dissolve(by="parent_reg").sort_index()
    logging.info("Prepared %d marine label groups; gap samples %.1f m", len(grouped), sample_metres)
    seeds = dict(zip(grouped.index, grouped.geometry))
    # Repair the coarse source's artificial eastern seam (179.999897 degrees).
    # Only label geometry changes; the detailed ocean footprint stays untouched.
    def close_seam(x, y, z=None):
        x = np.asarray(x)
        return np.where(x >= 179.9998, 180.0, x), y
    seeds = {name: polygonal(transform(close_seam, g)) for name, g in seeds.items()}
    if active_conventions:
        seeds = apply_boundary_conventions(seeds, water, active_conventions)
    names = sorted(seeds)
    for i, name in enumerate(names):
        for other in names[i + 1:]:
            overlap = seeds[name].intersection(seeds[other]).intersection(water).area
            if overlap > AREA_TOLERANCE_DEG2:
                raise ValueError(f"Conflicting coarse marine labels: {name}, {other}: {overlap} deg²")
    chunks = {name: [polygonal(water.intersection(seeds[name]))] for name in names}
    logging.info("Clipped marine labels to the detailed water footprint")
    covered = shapely.union_all([g[0] for g in chunks.values()])
    gaps = shapely.get_parts(polygonal(water.difference(covered)))
    logging.info("Assigning %d coastal gap components", len(gaps))
    tree = shapely.STRtree(list(seeds.values()))
    stats = {"single_group_gaps": 0, "ambiguous_gaps": 0, "isolated_gaps": 0}
    for gap in gaps:
        if gap.is_empty:
            continue
        indices = tree.query(gap, predicate="intersects")
        candidates = {names[int(i)]: seeds[names[int(i)]] for i in indices}
        if not candidates:
            stats["isolated_gaps"] += 1
            # Search a local neighbourhood; all qualifying groups participate,
            # rather than accepting an arbitrary first nearest-index tie.
            radius = 0.05
            while not candidates and radius <= 360:
                indices = tree.query(gap.envelope.buffer(radius), predicate="intersects")
                candidates = {names[int(i)]: seeds[names[int(i)]] for i in indices}
                radius *= 2
            if not candidates:
                raise ValueError("No marine label found for water component")
        if len(candidates) == 1:
            stats["single_group_gaps"] += 1
        else:
            stats["ambiguous_gaps"] += 1
            logging.info("Splitting ambiguous gap bounds=%s groups=%s", gap.bounds, sorted(candidates))
        for name, piece in _gap_pieces(gap, candidates, sample_metres).items():
            if not piece.is_empty:
                chunks[name].append(piece)
    regions = {name: polygonal(shapely.union_all(chunks[name])) for name in names}
    # Reapply explicit cuts after inference so no inferred gap can cross them.
    if active_conventions:
        regions = apply_boundary_conventions(regions, water, active_conventions)
    validate_partition(water, regions)
    logging.info("Ocean gap assignments: %s", stats)
    return gpd.GeoDataFrame({"parent_reg": names}, geometry=[regions[n] for n in names], crs=marine.crs)


def validate_partition(water, regions, tolerance=AREA_TOLERANCE_DEG2):
    """Reject lost/added water, invalid geometries, and positive-area overlaps."""
    values = list(regions.values())
    if not all(g.is_valid and not g.is_empty for g in values):
        raise ValueError("Ocean partition contains empty or invalid regions")
    error = shapely.union_all(values).symmetric_difference(water).area
    if error > tolerance:
        raise ValueError(f"Ocean partition changes water footprint by {error} deg²")
    for i, a in enumerate(values):
        for b in values[i + 1:]:
            if a.intersection(b).area > tolerance:
                raise ValueError("Ocean partition contains overlapping groups")
