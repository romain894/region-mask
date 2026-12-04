Natural Earth ocean partition
=============================

Purpose and scope
-----------------

The detailed Natural Earth ocean defines water coverage. The marine-polygons
layer supplies labels, not coastline precision. Marine polygons are grouped
into eleven ocean regions with the Indian Ocean split at 146.9167 degrees east,
and generation rejects any feature touching another group while more than two
degrees from its own group. This is a derived research dataset, not an
authoritative maritime boundary product. No Marine Regions geometry is
incorporated.

Footprint and country alignment
--------------------------------

Invalid input polygons are repaired with Shapely ``make_valid``; polygonal
components and holes are retained, without an area-based deletion threshold.
The detailed ocean is then clipped against repaired copies of prepared countries.
The country output itself is unchanged. Both regional oceans and the two-class
land/ocean product use this same water footprint.

This removes land/water overlap but does **not** guarantee complete coverage of
the world: some islands excluded by the ocean are missing from the country layer.
Replacing the ocean by the complement of countries would incorrectly flood
these islands. Remaining gaps must be reviewed as land-data issues, not assigned
automatically to a sea. Clipping also cannot make all nearby, nonintersecting
country and ocean coastline vertices identical.

Labelling coastal gaps
----------------------

The ordered Voronoi operation requires Shapely 2.1 or newer with GEOS 3.12 or
newer. Check the linked GEOS version when using a custom Shapely build.

After dissolving the original marine polygons into the existing groups:

* Close the coarse source's artificial eastern longitude seam: label vertices
  at or east of 179.9998 degrees are moved to 180 degrees. Detailed water
  coordinates are not snapped.
* Apply the explicit local boundary conventions below and intersect labels with
  detailed water. Unmapped labels, isolated cross-group misassignments, and
  material cross-group source overlaps raise errors.
* Assign a gap touching just one label to that group. For isolated components,
  search an expanding neighbourhood, starting at 0.05 degrees and doubling,
  until label candidates are found.
* Split gaps with multiple candidates using sampled-boundary Voronoi cells in
  a local azimuthal-equidistant projection. Sample spacing is 500 metres.
  Shared inter-seed seams and coincident multi-owner sample vertices (such as
  triple junctions) are excluded before tessellation so inferred separators are
  symmetric and independent of alphabetical label order. Sample sites alone are
  rounded to one millimetre to avoid near-duplicate vertices destabilizing the
  tessellation.
* Inverse-project separators, densifying their projected edges at 500 metres,
  then clip against the original water geometry. The detailed coastline is not
  round-tripped through the projection. Sequential clipping conserves remaining
  water; the last sorted candidate receives any numerical remainder.

The old nearest-geometry join gave every touching group distance zero and kept
the first match, assigning an entire connected gap arbitrarily. Splitting avoids
that failure. The replacement is nevertheless an **inference**, dependent on
coarse labels, candidate selection, projection and sampling. The 500-metre
spacing is neither coastline resolution nor a guaranteed error bound. Studies
sensitive to inferred boundaries should compare smaller sampling spacings using
``partition_ocean(sample_metres=...)`` and inspect local results.

Explicit local boundary conventions
-----------------------------------

Where coarse Natural Earth marine polygons overshoot the detailed 10m coastline
or misplace an open-sea boundary across coastal inlets and archipelagos, gap
filling alone cannot correct the mislabelled strips. Seven documented local
window overrides are applied before and after gap inference (zero-width lines
extended into land; no water is removed):

* **Gibraltar** — window ``(-6.3, 35.6, -5.1, 36.4)``: straight longitude/latitude
  cut through approximate IHO S-23 (1953) cape anchors — Cape Trafalgar
  ``(-6.035, 36.183)`` and Cape Spartel ``(-5.922, 35.790)`` — separating North
  Atlantic Ocean (west) from Mediterranean Region (east).
* **Shetland** — window ``(-1.563542, 60.35, -1.004739, 60.58)``: straight cut
  connecting Natural Earth's existing west ``(-1.563542, 60.504963)`` and east
  ``(-1.004739, 60.548888)`` Norwegian Sea / North Atlantic open-sea vertices
  across the archipelago, removing the coarse diagonal dip into Mainland
  Shetland's eastern voes (Arctic Ocean north, North Atlantic Ocean south).
* **Sunda Strait** — window ``(105.130203, -6.78, 105.35, -6.51)``: straight cut
  from Natural Earth's Sumatra-to-Panaitan vertex ``(105.130203, -6.606056)``
  across Panaitan Island and Panaitan Strait into Java (Ujung Kulon), removing
  coarse Indian Ocean slivers wrapped around Panaitan's north and east shores.
* **SW Sumbawa** — window ``(116.82, -9.12, 117.02, -9.02)``: terminates the
  Bali Sea / Indian Ocean line at Sumbawa's southwest cape (~116.82 E),
  reassigning detached south-coast Bali Sea slivers to Indian Ocean.
* **Talaud Islands** — window ``(126.645531, 3.80, 126.939828, 4.35)``:
  piecewise-linear cut through Salebabu and Karakelong connecting Natural
  Earth's SW ``(126.645531, 4.003735)`` and SE ``(126.939828, 4.279946)``
  open-sea vertices along the IHO S-23 (1953) Molucca Sea / Philippine Sea
  alignment, removing coarse coastal slivers on both sides (North Pacific Ocean
  northwest, South China and Easter Archipelagic Seas southeast).
* **West Papua (Adi Island)** — window ``(133.31, -4.26346, 133.55, -3.70)``:
  connects Natural Earth's Ceram Sea / Arafura Sea line cleanly across Adi
  Island to the Bomberai headland, removing both the north-bay Ceram Sea
  overshoot and coarse Arafura Sea slivers wrapped around northwest Adi Island.
* **Tasmania South East Cape** — window ``(146.30, -43.75, 146.95, -43.45)``:
  enforces the IHO S-23 (1953) South East Cape meridian (``146.9167 E``) against
  coarse Tasman Sea overshoot along Tasmania's southwest coast while keeping
  east-facing Recherche Bay in South Pacific Ocean.

The named limits reference `IHO S-23, third edition (1953)
<https://iho.int/uploads/user/pubs/standards/s-23/S-23_Ed3_1953_EN.pdf>`_.
The numerical anchors and planar lines above are explicit project conventions,
not claims of exact digitization of official IHO coordinates or geodesic limits.
They should be reviewed for the intended scientific application.

Validation and release review
-----------------------------

Generation rejects empty or invalid output regions, water-footprint changes,
and positive-area group overlaps above ``1e-9`` square degrees. This is a
numerical topology tolerance, not a physical accuracy claim or a minimum
retained feature size. Synthetic tests cover gap splitting, ordering, tiny water
components, holes, invalid polygons, land clipping and the Gibraltar cut.

Run ``make test`` and ``make regression``. The latter regenerates shapefiles and
NetCDF products and writes Markdown and machine-readable comparisons, including
per-region geometry differences and array changes. These scientific corrections
are expected to fail comparison with the old pinned baseline. Do not loosen
regression tolerances or silently update the baseline to hide those differences.
Review geography, water coverage and changed cells before promoting outputs.
Byte-level NetCDF reproducibility and numerical-array agreement remain distinct
checks. Passing topology tests does not establish correctness of every sea label.
