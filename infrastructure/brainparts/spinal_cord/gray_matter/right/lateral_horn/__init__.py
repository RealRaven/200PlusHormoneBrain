"""
infrastructure.brainparts.spinal_cord.gray_matter.right.lateral_horn
=====================================================================

Anatomical Hierarchy
--------------------
::

    brainparts
    └── spinal_cord
        └── gray_matter
            └── right
                └── lateral_horn   <-- THIS MODULE

**Primary synonym:** Right lateral horn; right intermediolateral
cell column (**right IML**); right intermediolateral nucleus;
right lateral gray column; the **right sympathetic preganglionic
column**; the **right autonomic horn**. **The right lateral horn
and the right IML are the SAME STRUCTURE** — they are **synonyms**,
not siblings. **Segmentally restricted: T1–L2 only.**
**Cytoarchitectonic designation:** **Not a Brodmann area.** The
right lateral horn is a **compact cell column within Rexed lamina
VII** (the **right intermediate gray**) — at **T1–L2 only**. The
**right preganglionic sympathetic neurons** are **cholinergic** —
they release **acetylcholine** onto the **postganglionic
sympathetic neurons** in the **sympathetic chain** (or
**prevertebral ganglia**). The **postganglionic sympathetic
neurons** are **noradrenergic** (except **sudomotor** neurons,
which are **cholinergic** postganglionic). **The lateral horn
is cholinergic preganglionic — NOT noradrenergic
postganglionic** — this is the **most common
neurotransmitter-attribution trap** for the lateral horn.
**Part of:** The **right** gray matter container —
specifically, a **compact subregion within the right
intermediate gray (lamina VII)**, positioned **laterally** in
the right gray matter at **T1–L2 only**, **between the right
dorsal horn** (dorsomedial) and the **right ventral horn**
(ventrolateral).
**Structural parent:** ``.../spinal_cord/gray_matter/right/`` →
**direct child** of the right gray matter.
**Structural children:** **None.** This is a **leaf** module.
The **segmental restriction (T1–L2)**, the **topographic
subpopulations** (vasomotor, sudomotor, pilomotor,
cardiopulmonary, visceral), and the **rostrocaudal
topography** (T1 → head/upper limb; T2–T6 → upper trunk;
T7–T12 → lower trunk/viscera; L1–L2 → lower limb/pelvis) are
documented as **prose**, not as structural children.
**Boundary status (SEGMENTALLY LIMITED TO T1–L2 — NOT present
at cervical, lower lumbar, sacral, or coccygeal levels):**
**Boundary case — the right lateral horn exists ONLY at
T1–L2.** There is **no right lateral horn at C1–C8** (the
cervical segments have **no preganglionic sympathetic
outflow**), **no right lateral horn at L3–L5** (the
preganglionic sympathetic outflow ends at L2), **no right
lateral horn at S1–S5** (the sacral segments have
**preganglionic parasympathetic**, NOT sympathetic, outflow —
in the **sacral parasympathetic nucleus**, **NOT** in a
"lateral horn"), and **no right lateral horn at Co1**.
Consumers must **not** look for the right lateral horn at
**any segment outside T1–L2** — the **lateral horn is a
segmentally restricted structure**, and this is the **single
most consequential fact** about it.
**Boundary status (NOT the right dorsal horn — the SENSORY
sibling):** **Boundary case — the right lateral horn is NOT
the right dorsal horn.** The **right dorsal horn**
(``.../spinal_cord/gray_matter/right/dorsal_horn/``) is the
**right sensory** gray matter — **laminae I–VI** — the
**primary afferent reception and integration** region. The
**right lateral horn** (here) is the **right autonomic**
gray matter — **a compact column within lamina VII** — the
**preganglionic sympathetic** source. **They are DIFFERENT
HORN REGIONS** with **different functions** (sensory
integration vs. autonomic output) and **different segmental
distributions** (dorsal horn **pan-segmental**; lateral horn
**T1–L2 only**). Consumers must **not** conflate the two —
**"dorsal" = sensory (pan-segmental); "lateral" = autonomic
(T1–L2 only)**.
**Boundary status (NOT the right ventral horn — the MOTOR
sibling):** **Boundary case — the right lateral horn is NOT
the right ventral horn.** The **right ventral horn**
(``.../spinal_cord/gray_matter/right/ventral_horn/``) is the
**right motor** gray matter — **laminae VIII–IX** —
containing the **right alpha and gamma motor neurons**. The
**right lateral horn** (here) is the **right autonomic**
gray matter — a **compact column within lamina VII** —
containing the **right preganglionic sympathetic** neurons.
**They are DIFFERENT HORN REGIONS** with **different
neurotransmitters** (motor: acetylcholine at neuromuscular
junction; lateral horn: **acetylcholine preganglionic**) and
**different targets** (motor: **skeletal muscle**; lateral
horn: **sympathetic chain / prevertebral ganglia**).
Consumers must **not** conflate the two — **"ventral" =
somatic motor; "lateral" = autonomic (T1–L2 only)**.
**Boundary status (NOT the right intermediate gray as a WHOLE
— the lateral horn is a SUBSET of lamina VII):** **Boundary
case — the right lateral horn is NOT the right intermediate
gray.** The **right intermediate gray** (**right Rexed
lamina VII**) is the **transition zone** between the dorsal
and ventral horns — it spans **all segments** and contains
**multiple functionally distinct cell groups**:
*   the **right IML** (**right lateral horn** — the
    preganglionic sympathetic source, **T1–L2 only**),
*   the **right Clarke's column** (**nucleus dorsalis /
    nucleus thoracicus posterior** — the proprioceptive
    relay to the **dorsal spinocerebellar tract**, **T1–L2
    only**),
*   the **right sacral parasympathetic** nucleus (**S2–S4**
    — the preganglionic parasympathetic source),
*   **right Onuf's nucleus** (**S2–S4** — the **sphincter
    motor** nucleus, **somatic motor**, **NOT autonomic**),
*   and **other lamina VII interneurons** across the cord.
**The right lateral horn is ONLY the right IML component of
lamina VII.** Consumers must **not** conflate the **right
lateral horn** with the **right intermediate gray as a
whole** — the **lateral horn is one cell column within a
heterogeneous lamina**.
**Boundary status (NOT Clarke's column — the HIGHEST-RISK
SIBLING, because it is in the SAME LAMINA and the SAME
SEGMENTS):** **Boundary case — the right lateral horn is NOT
right Clarke's column (nucleus dorsalis / nucleus
thoracicus posterior).** **This is the highest-risk sibling
confusion for the lateral horn**, because Clarke's column is
**also a compact cell column within lamina VII** and **also
T1–L2 only** — the two are **anatomically adjacent**
(Clarke's column is **medial** to the IML) and **segmentally
co-extensive**. **But they are DIFFERENT FUNCTIONAL
STRUCTURES**:
*   **Right Clarke's column** — the **proprioceptive relay**
    — receives **muscle spindle and Golgi tendon organ**
    afferents (via the **dorsal root**) and projects to the
    **right dorsal spinocerebellar tract** → **right
    cerebellum** (via the **inferior cerebellar peduncle**).
    **Somatic sensory / proprioceptive.**
*   **Right lateral horn (right IML)** — the **autonomic
    preganglionic sympathetic** source — projects via the
    **right ventral root** → **right white ramus
    communicans** → **right sympathetic chain** (or
    prevertebral ganglia). **Autonomic.**
**They are in the SAME lamina, at the SAME segments, adjacent
to each other — but they are functionally OPPOSITE.**
Consumers must **not** conflate the two — **Clarke's column =
proprioception; lateral horn = sympathetic**. The **same-lamina,
same-segment adjacency** makes this the **most
under-appreciated boundary** in the gray-matter branch.
**Boundary status (NOT the right sacral parasympathetic nucleus
— DIFFERENT SEGMENT, DIFFERENT FUNCTION):** **Boundary case —
the right lateral horn is NOT the right sacral parasympathetic
nucleus.** The **right sacral parasympathetic** nucleus is in
the **right intermediate gray (lamina VII)** at **S2–S4** —
it contains the **right preganglionic parasympathetic**
neurons, projecting to the **pelvic splanchnic nerves** →
**pelvic ganglia / intramural ganglia** (bladder, rectum,
reproductive organs). **The right lateral horn is at T1–L2**
— **sympathetic**, not parasympathetic. **They are DIFFERENT
NERVOUS-SYSTEM DIVISIONS** (sympathetic vs. parasympathetic)
and **DIFFERENT SEGMENTS** (T1–L2 vs. S2–S4). **Some clinical
texts loosely refer to the sacral parasympathetic nucleus as
the "sacral lateral horn" — this is IMPRECISE, because the
lateral horn is CANONICALLY the T1–L2 sympathetic column
only.** Consumers must **not** conflate the two — **the
lateral horn is sympathetic T1–L2; the sacral parasympathetic
nucleus is parasympathetic S2–S4.** If a consumer encounters
the phrase "sacral lateral horn" in a clinical source, it
refers to the **sacral parasympathetic nucleus**, **not** to a
second lateral horn.
**Boundary status (NOT Onuf's nucleus — DIFFERENT FUNCTION,
DIFFERENT NEUROTRANSMITTER):** **Boundary case — the right
lateral horn is NOT right Onuf's nucleus.** **Onuf's nucleus**
is in the **right intermediate gray (lamina VII)** at
**S2–S4** — it contains the **right somatic motor neurons**
that innervate the **external urethral and anal sphincters**.
**Onuf's nucleus is SOMATIC MOTOR**, **not autonomic** — it is
**cholinergic** like other somatic motor neurons, but its
**target is skeletal muscle** (the sphincters), **not** the
sympathetic chain. **Onuf's nucleus is at S2–S4**, **not
T1–L2** — it is **not** in the lateral horn. Consumers must
**not** conflate the two — **Onuf's nucleus = somatic motor
sphincter control (S2–S4); lateral horn = preganglionic
sympathetic (T1–L2)**.
**Boundary status (NOT the right sympathetic chain or the right
sympathetic trunk — the PNS near-homograph, NAME TRAP #1):**
**Boundary case — the right lateral horn is NOT the right
sympathetic chain.** The **right sympathetic chain** (right
sympathetic trunk, right paravertebral ganglia) is a **PNS**
structure — the **bilateral chain of paravertebral ganglia**
that lies **outside** the vertebral canal. The **right lateral
horn** (here) is **CNS gray matter** — the **preganglionic
sympathetic** source whose axons **project to** the right
sympathetic chain via the **right white ramus communicans**
and the **right ventral root**. **The right lateral horn is
the CNS SOURCE; the right sympathetic chain is the PNS
RELAY.** Consumers must **not** conflate the two —
**"sympathetic" is a functional descriptor shared by both,
but the lateral horn is CNS preganglionic and the chain is
PNS postganglionic**.
**Boundary status (NOT the right prevertebral ganglia — the
PNS near-homograph, NAME TRAP #2):** **Boundary case — the
right lateral horn is NOT the right prevertebral ganglia.**
The **right prevertebral ganglia** (celiac, superior
mesenteric, inferior mesenteric, aorticorenal — **midline or
paravertebral**, so the "right" prefix is functional rather
than strictly structural) are **PNS** structures — they lie
**near the aorta**, anterior to the vertebral column. The
**right lateral horn** projects **indirectly** to the
prevertebral ganglia (via the **splanchnic nerves** — which
are **postganglionic** from the sympathetic chain to the
prevertebral ganglia, then **postganglionic** again from the
prevertebral ganglia to target organs). **The lateral horn is
CNS; the prevertebral ganglia are PNS.** Consumers must **not**
conflate the two.
**Boundary status (NOT the right adrenal medulla — the
neuroendocrine modified sympathetic ganglion):** **Boundary
case — the right lateral horn is NOT the right adrenal
medulla.** The **right adrenal medulla** is the
**neuroendocrine** modified sympathetic ganglion — it is
**innervated directly** by the **preganglionic sympathetic
fibers** from the **lateral horn** (via the **splanchnic
nerves**, which pass **through** the sympathetic chain
**without synapsing** and synapse directly on **chromaffin
cells** in the adrenal medulla). The **right adrenal medulla
releases epinephrine and norepinephrine** into the
**systemic circulation** — it is an **endocrine organ**, not
a **neuron**. The **right lateral horn** is the **CNS
preganglionic source**; the **right adrenal medulla** is the
**neuroendocrine target**. Consumers must **not** conflate
the two — **the adrenal medulla is a modified sympathetic
ganglion, NOT part of the cord**.
**Boundary status (NOT the right lateral column / right
lateral funiculus — the WHITE-MATTER near-homograph, NAME
TRAP #3):** **Boundary case — the right lateral horn is NOT
the right lateral column.** The **right lateral column**
(right lateral funiculus) is the **white-matter** region in
the right cord — it contains the **right lateral
corticospinal tract**, the **right spinothalamic tract**, the
**right rubrospinal tract**, and the **right spinocerebellar
tracts**. The **right lateral horn** (here) is **gray
matter** — a **compact cell column within lamina VII** at
**T1–L2 only**. **They are DIFFERENT TISSUE TYPES** — the
**lateral column is white matter** (axonal pathways); the
**lateral horn is gray matter** (neuronal cell bodies).
**"Lateral" is a shared positional prefix, NOT a shared
structure.** Consumers must **not** conflate the **lateral
horn** with the **lateral column** — **"horn" ≠ "column"**,
and **"gray" ≠ "white"**. The two are **physically adjacent**
(the lateral column is **lateral** to the lateral horn) but
**functionally distinct**.
**Boundary status (NOT the right lateral corticospinal tract or
the right spinothalamic tract — the WHITE-MATTER near-
homograph, NAME TRAP #4):** **Boundary case — the right
lateral horn is NOT the right lateral corticospinal tract or
the right spinothalamic tract.** Those are **white-matter
tracts** in the **right lateral funiculus** — the **right
lateral corticospinal tract** is the **descending motor**
pathway (from the **left** cortex); the **right spinothalamic
tract** is the **ascending pain / temperature** pathway (from
the **left** dorsal horn). The **right lateral horn** is
**gray matter** — the **right preganglionic sympathetic**
source. **They are DIFFERENT TISSUE TYPES and DIFFERENT
FUNCTIONAL SYSTEMS** (motor / sensory vs. autonomic).
Consumers must **not** conflate the **lateral horn** with
either **white-matter tract**.
**Boundary status (NOT the right gray commissure or the
anterior white commissure — the CROSSING structures):**
**Boundary case — the right lateral horn is NOT the right
gray commissure or the anterior white commissure.** The
**right half of the gray commissure** (**lamina X**) is the
**midline band** of gray matter surrounding the **central
canal**; the **anterior white commissure** is the
**white-matter crossing** where the **spinothalamic** and
**anterior corticospinal** fibers **cross the midline**. The
**right lateral horn** is the **right lateralized**
preganglionic sympathetic column — **NOT** the midline,
**NOT** a crossing structure. Consumers must **not** conflate
the two — the **commissures are midline crossing**; the
**lateral horn is lateralized preganglionic output**.
**Boundary status (NOT the right ventral root — the EXIT
PATHWAY is not the horn):** **Boundary case — the right
lateral horn is NOT the right ventral root.** The **right
ventral root** is the **PNS motor / autonomic exit pathway**
— it contains the **right alpha and gamma motor axons** (from
the ventral horn) and the **right preganglionic sympathetic
axons** (from the lateral horn). The **right lateral horn** is
the **CNS source** whose preganglionic axons **exit via** the
right ventral root → **right white ramus communicans** →
**right sympathetic chain**. **The ventral root is the
exit; the lateral horn is the source.** Consumers must
**not** conflate the two — the **ventral root is PNS /
axonal**; the **lateral horn is CNS gray matter**.
**Boundary status (NOT the central autonomic network —
hypothalamus, PAG, NTS, RVLM — those are HIGHER-ORDER
autonomic sources):** **Boundary case — the right lateral horn
is NOT the central autonomic network (CAN).** The **CAN**
includes the **hypothalamus** (the **master autonomic
regulator**), the **periaqueductal gray (PAG)**, the
**nucleus tractus solitarius (NTS)** (the **autonomic
afferent relay**), the **rostral ventrolateral medulla
(RVLM)** (the **vasomotor premotor nucleus**), and other
**brainstem autonomic nuclei**. The **right lateral horn** is
the **spinal preganglionic** level of the autonomic
neuraxis — **downstream** of the CAN. **The CAN is the
higher-order integrator; the lateral horn is the final CNS
output.** Consumers must **not** conflate the two — the
**hypothalamus / PAG / NTS / RVLM** are **brainstem and
forebrain autonomic nuclei**; the **lateral horn is the
spinal preganglionic output**.
**Boundary status (NOT a single uniform population —
TOPOGRAPHIC SUBSETS and CHOLINERGIC / noradrenergic
attribution):** **Boundary case — the right lateral horn is
NOT a single uniform population, and it is NOT
noradrenergic.** The right lateral horn is **topographically
organized**:
*   **Rostrocaudal topography** — T1 → head / upper limb;
    T2–T6 → upper trunk / cardiopulmonary; T7–T12 → lower
    trunk / abdominal viscera; L1–L2 → lower limb / pelvis.
*   **Functional subsets** — vasomotor (blood vessels),
    sudomotor (sweat glands), pilomotor (hair follicles),
    cardiopulmonary (heart, lungs), visceral (abdominal
    organs), and adrenal-medullary (chromaffin cells via
    the splanchnic nerves).
**And the neurons are CHOLINERGIC** — the **preganglionic
sympathetic neurons release acetylcholine**, not
norepinephrine. The **postganglionic sympathetic neurons
release norepinephrine** (except **sudomotor**, which is
cholinergic postganglionic). **"Sympathetic = noradrenergic"
is true only for POSTGANGLIONIC — the PREGANGLIONIC lateral
horn is CHOLINERGIC.** Consumers must **not** conflate the
preganglionic cholinergic lateral horn with the
postganglionic noradrenergic sympathetic chain — this is the
**most common neurotransmitter-attribution trap** for the
lateral horn.
**Boundary status (NOT a SLEA component — the right lateral
horn is outside the extended amygdala):** **Boundary case —
the right lateral horn is SLEA-FREE.** The **SLEA continuum**
includes the **central nucleus** (amygdala), the **BNST**,
the **ventral pallidum**, and the **nucleus accumbens** — all
**forebrain** structures. The **right lateral horn** is
**right segmental autonomic gray matter** — it is **not** an
extended-amygdala component, and it carries **no SLEA
warning**. Consumers must **not** import the SLEA warning
into the right lateral horn.

Overview
--------
The right lateral horn is the **right autonomic gray matter**
of the spinal cord — a **compact cell column within Rexed
lamina VII** (the **right intermediate gray**), **segmentally
restricted to T1–L2**, containing the **right preganglionic
sympathetic neurons**. It is the **right IML**
(intermediolateral cell column) — **the same structure under a
different name** — and it is the **right CNS source** of the
**sympathetic outflow** to the **right sympathetic chain**,
the **prevertebral ganglia**, and the **adrenal medulla**.

**The right lateral horn exists ONLY at T1–L2.** This is the
**single most consequential fact** about the lateral horn.
There is **no right lateral horn at cervical, lower-lumbar,
sacral, or coccygeal segments** — the **sympathetic
preganglionic outflow is T1–L2 only**. The **sacral
parasympathetic** outflow (S2–S4) is in the **sacral
parasympathetic nucleus** — sometimes **loosely called the
"sacral lateral horn"** in clinical texts, but **this is
imprecise**: the **lateral horn** is **canonically T1–L2
sympathetic only**.

**The right lateral horn is the right IML — the SAME
structure, two names.** "**Lateral horn**" is the
**gross-anatomical** descriptor (the small lateral projection
of the gray matter at T1–L2); "**intermediolateral cell
column / IML**" is the **cytoarchitectonic** descriptor (the
compact cell column in lamina VII). **They are synonyms, not
siblings.** A consumer that looks for "the IML" and "the
lateral horn" as **separate structures** is looking for **the
same thing twice**.

**The right lateral horn is CHOLINERGIC preganglionic — NOT
noradrenergic postganglionic.** The **right preganglionic
sympathetic neurons** release **acetylcholine** onto the
**right postganglionic sympathetic neurons** (in the right
sympathetic chain or prevertebral ganglia). The
**postganglionic neurons** are **noradrenergic** (except
**sudomotor**, which is **cholinergic postganglionic**).
**"Sympathetic = noradrenergic" is true only for the
postganglionic stage** — the **lateral horn itself is
cholinergic**. This is the **most common
neurotransmitter-attribution trap** for the lateral horn.

**The right lateral horn is NOT Clarke's column — despite
being in the SAME lamina (VII) and the SAME segments
(T1–L2).** This is the **highest-risk sibling confusion** for
the lateral horn — the two are **anatomically adjacent**
(Clarke's column is **medial** to the IML) and **segmentally
co-extensive** — but they are **functionally opposite**:
*   **Clarke's column** — **proprioceptive relay** to the
    **dorsal spinocerebellar tract** — **somatic sensory**.
*   **Lateral horn (IML)** — **preganglionic sympathetic**
    output to the **sympathetic chain** — **autonomic**.
Consumers must **not** conflate the two — **same lamina, same
segment, DIFFERENT STRUCTURE**.

**The right lateral horn is a CNS structure — NOT the PNS
sympathetic chain.** The **right sympathetic chain**,
**right prevertebral ganglia**, and **right adrenal medulla**
are **PNS / neuroendocrine** structures that **receive** the
lateral horn's preganglionic axons. **The lateral horn is the
CNS source; the chain, ganglia, and adrenal medulla are the
PNS / endocrine targets.**

**The right lateral horn is SLEA-FREE.** It is **right
segmental autonomic gray matter** — not an extended-amygdala
component, and it carries **no SLEA warning**.

Segmental and Topographic Composition (prose, not structural
children)
-------------------------------------------------------------------
The right lateral horn is **segmentally restricted** and
**topographically organized** — documented as **prose**, not
as structural children:

*   **T1** — the **head and upper limb** sympathetic
    (pupillary dilator, eyelid smooth muscle — Müller's
    muscle, facial sweat glands, upper-limb vasculature).
    **The T1 level is the canonical Horner's syndrome
    source.**

*   **T2–T6** — the **upper trunk and cardiopulmonary**
    sympathetic (cardiac acceleration, bronchodilation,
    upper-trunk vasculature and sweat glands).

*   **T7–T12** — the **lower trunk and abdominal viscera**
    sympathetic (splanchnic outflow to the celiac and
    superior mesenteric ganglia; adrenal medullary
    innervation via the **greater and lesser splanchnic
    nerves**).

*   **L1–L2** — the **lower limb and pelvic** sympathetic
    (lower-limb vasculature and sweat glands, pelvic
    visceral modulation).

*   **Functional subsets** (topographically overlapping
    with the rostrocaudal axis):
    - **Vasomotor** — blood-vessel constriction.
    - **Sudomotor** — sweat-gland activation (the
      **postganglionic sudomotor neuron is cholinergic**,
      unlike most postganglionic sympathetic neurons).
    - **Pilomotor** — hair-follicle arrector pili muscle
      contraction (goosebumps).
    - **Cardiopulmonary** — heart rate, contractility,
      bronchial smooth muscle.
    - **Visceral** — splanchnic vasoconstriction, GI
      motility modulation, adrenal medullary secretion.
    - **Adrenal medullary** — the **preganglionic fibers
      pass THROUGH the sympathetic chain without synapsing**
      and synapse directly on **chromaffin cells** in the
      adrenal medulla — the **canonical exception** to the
      "two-neuron" sympathetic chain.

**These segmental and functional topographies are prose, not
structural children.** The tree wires the **lateral_horn** as
a **single leaf** under the right gray matter — the
**T1–L2 segmental restriction** and the **vasomotor /
sudomotor / pilomotor / cardiopulmonary / visceral /
adrenal-medullary** subsets are **prose**, not structural
children. Consumers that need **segmental-level** resolution
should consult the references (Pick, 1970; Janig, 2006;
Watson et al., 2009), not the tree.

Function in the Human Brain
---------------------------
The right lateral horn's functions are **preganglionic
sympathetic outflow** — **NOT sensory integration, NOT motor
output**:

*   **Vasomotor Control (Right Lateral Horn → Right Sympathetic
    Chain → Blood Vessels):** The right preganglionic
    sympathetic neurons (T1–L2) project to the right
    sympathetic chain, whose **postganglionic noradrenergic**
    neurons **constrict** blood vessels (skin, splanchnic,
    muscle). This is the **right vasomotor outflow** — the
    **canonical "fight-or-flight" vascular response**.

*   **Sudomotor Control (Right Lateral Horn → Right Sympathetic
    Chain → Sweat Glands):** The right preganglionic
    sympathetic neurons project to the **right sudomotor
    postganglionic neurons** — which are **cholinergic**
    (the **canonical exception** to noradrenergic
    postganglionic). They **activate sweat glands** —
    **thermoregulation**.

*   **Pilomotor Control (Right Lateral Horn → Right Sympathetic
    Chain → Arrector Pili):** The right preganglionic
    sympathetic neurons project to the **right pilomotor
    postganglionic neurons**, which **contract the arrector
    pili muscles** — **goosebumps**.

*   **Cardiopulmonary Control (Right Lateral Horn → Right
    Sympathetic Chain → Heart, Lungs):** The right preganglionic
    sympathetic neurons (T2–T6) project to the **right cardiac
    and pulmonary postganglionic neurons** — **heart rate and
    contractility increase**, **bronchial smooth muscle
    relaxes**. This is the **right cardiopulmonary sympathetic
    outflow**.

*   **Visceral Control (Right Lateral Horn → Right Splanchnic
    Nerves → Prevertebral Ganglia):** The right preganglionic
    sympathetic neurons (T7–T12) project via the **right
    greater and lesser splanchnic nerves** to the **celiac
    and superior mesenteric ganglia** — **splanchnic
    vasoconstriction**, **GI motility modulation**.

*   **Adrenal Medullary Secretion (Right Lateral Horn → Right
    Splanchnic Nerves → Adrenal Medulla):** The right
    preganglionic sympathetic neurons project via the **right
    splanchnic nerves** — **passing THROUGH the right
    sympathetic chain without synapsing** — to synapse
    directly on **chromaffin cells** in the **right adrenal
    medulla**. The chromaffin cells release **epinephrine
    and norepinephrine** into the **systemic circulation** —
    the **neuroendocrine sympathetic output** that produces
    the **systemic "fight-or-flight" catecholamine surge**.
    **The adrenal medulla is the canonical exception** to
    the "two-neuron" sympathetic chain — it is a **modified
    sympathetic ganglion** with **direct preganglionic
    innervation** and **endocrine output**.

*   **NOT a sensory nucleus, NOT a somatic motor nucleus,
    NOT a higher-order autonomic regulator.** The right
    lateral horn is the **spinal preganglionic sympathetic
    source** — **NOT** the **dorsal horn** (sensory), **NOT**
    the **ventral horn** (somatic motor), **NOT** the
    **hypothalamus / PAG / NTS / RVLM** (higher-order
    autonomic regulation). This is the **central boundary**
    between the lateral horn and its neighbors.

**The unifying theme:** the right lateral horn is the **right
preganglionic sympathetic source** — a **compact cell column
within lamina VII at T1–L2 only**, **cholinergic**, projecting
to the **right sympathetic chain**, the **prevertebral
ganglia**, and the **adrenal medulla**. It is **SLEA-free**,
**CNS**, and **NOT the PNS sympathetic chain** — and it is
**NOT Clarke's column**, despite sharing the **lamina (VII)**
and the **segments (T1–L2)**.

Associated Disorders
--------------------
The right lateral horn has **strong, named clinical
associations** — **autonomic dysreflexia**, **Horner's
syndrome** (indirectly), **complex regional pain syndrome**,
and **orthostatic hypotension** are the canonical
associations:

*   **Autonomic Dysreflexia (Spinal Cord Injury above T6 —
    the canonical lateral-horn disinhibition):** In **spinal
    cord injury above T6**, the **supraspinal inhibitory
    control** of the **lateral horn** is lost — noxious
    stimuli below the lesion (bladder distension, bowel
    impaction, pressure sores) trigger **uninhibited
    sympathetic outflow** from the **T6–L2 lateral horns**
    (bilateral) — producing **hypertensive crisis,
    bradycardia (via baroreceptor reflex), headache,
    flushing, and sweating**. **This is the canonical
    clinical demonstration of the lateral horn's role** —
    the **T6 level is the watershed** because the
    **splanchnic outflow (T7–T12)** is the **dominant
    vasomotor bed** (Hulsebosch, 2002; Teasell et al.,
    2000).

*   **Horner's Syndrome (the canonical sympathetic
    hypofunction — the lateral horn is the CENTRAL / first-
    order neuron):** **Horner's syndrome** (ptosis, miosis,
    anhidrosis, enophthalmos) results from **interruption of
    the sympathetic pathway** at **any of three levels**:
    **central (first-order neuron — hypothalamus → lateral
    horn)**, **preganglionic (second-order neuron — lateral
    horn → sympathetic chain)**, or **postganglionic
    (third-order neuron — sympathetic chain → target)**.
    **The right lateral horn is the central / first-order
    neuron in this three-neuron chain** — a **right lateral
    horn lesion** (e.g., **lateral medullary syndrome /
    Wallenberg**, **cervical cord lesion**, **syringomyelia
    at T1**) produces **ipsilateral Horner's**. Consumers
    must **not** attribute **all** Horner's to the lateral
    horn — **most** Horner's is **preganglionic or
    postganglionic** (the chain or the carotid plexus); the
    **lateral horn is the central** level.

*   **Complex Regional Pain Syndrome (CRPS — sympathetically
    maintained pain):** **Type I CRPS** (reflex sympathetic
    dystrophy) and **Type II CRPS** (causalgia) involve
    **sympathetically maintained pain** — the **sympathetic
    outflow** from the lateral horn contributes to the
    **vasomotor and sudomotor dysfunction** (temperature
    asymmetry, sweating asymmetry) and to the **pain
    maintenance**. **The lateral horn is the CNS source of
    the sympathetic outflow** — but the **primary pathology**
    is in the **peripheral and central pain processing**, not
    the lateral horn itself. Consumers must **not**
    attribute **all** CRPS to the lateral horn — the
    **lateral horn is the autonomic source**, but the
    **primary lesion is typically peripheral / central pain
    circuitry**.

*   **Orthostatic Hypotension (Spinal Cord Injury — loss of
    sympathetic tone):** In **cervical or high-thoracic**
    spinal cord injury, the **loss of supraspinal control of
    the T1–L2 lateral horns** (bilateral) produces **impaired
    vasomotor tone** — **orthostatic hypotension** and
    **autonomic instability**. The **lateral horn is the
    autonomic source** whose **supraspinal control is lost** —
    the **primary deficit is the loss of the descending
    hypothalamic / RVLM drive**, not the lateral horn neurons
    themselves.

*   **Multiple System Atrophy (MSA — autonomic failure with
    IML involvement):** **MSA** (especially **MSA-P**,
    previously striatonigral degeneration) involves
    **autonomic failure** with documented **IML (lateral
    horn) degeneration** — contributing to **neurogenic
    orthostatic hypotension, urinary incontinence, and
    erectile dysfunction**. **The lateral horn is one of the
    degenerative targets** — but MSA also involves the
    **substantia nigra, striatum, cerebellum, and
    brainstem** — the **lateral horn degeneration** is part
    of a **multisystem** picture.

*   **Ross Syndrome and Harlequin Syndrome (Sudomotor
    subdisorders):** **Ross syndrome** (segmental
    hypohidrosis, tonic pupil, hyporeflexia) and **Harlequin
    syndrome** (unilateral facial flushing and sweating) are
    **sudomotor** disorders involving the **sympathetic
    sudomotor pathway** — the **lateral horn is the CNS
    source** for the **sudomotor neurons** (T1–T2 for the
    face, T2–T6 for the upper trunk). Documented but
    **rare**.

*   **Sympathectomy (Surgical — the lateral horn is the
    TARGETED SOURCE, not the surgical site):** **Lumbar
    sympathectomy** (for hyperhidrosis, CRPS, Raynaud's) and
    **thoracic sympathectomy** (for palmar hyperhidrosis)
    **target the sympathetic chain**, **not the lateral
    horn** — but the **functional effect is interruption of
    the lateral horn's outflow**. Consumers must **not**
    conflate the **surgical site** (chain) with the **CNS
    source** (lateral horn) — the **sympathectomy is a PNS
    procedure** whose **CNS origin is the lateral horn**.

*   **NOT the substrate for the following:** The right
    lateral horn is **not** the substrate for **Parkinson's
    disease** (SNc), **Huntington's disease** (striatum),
    **Alzheimer's disease** (hippocampus, nucleus basalis),
    **Kluver-Bucy syndrome** (amygdala), **progressive
    supranuclear palsy** (SNr / STN), **SMA** (ventral
    horn), **polio** (ventral horn), or **ALS** (ventral
    horn + corticospinal). Its clinical relevance is
    **segmental autonomic** — **vasomotor / sudomotor /
    pilomotor / cardiopulmonary / visceral / adrenal
    medullary** — with **autonomic dysreflexia, Horner's
    syndrome, and CRPS** as the **canonical**
    lateral-horn associations.

Laterality Notes
----------------
This is the **right** lateral horn module. The right lateral
horn is **bilaterally symmetric** with the left in its
**basic organization** — and it carries **NO lateralization
warning** — but the **ipsilateral outflow** and the
**midline-coordination** of the sympathetic system are
**distinctive** and **must be documented**:

*   **Bilateral Symmetry (Basic Organization):** The right
    lateral horn is **structurally symmetric** with the left
    lateral horn — same **segmentally restricted T1–L2**
    distribution, same **cholinergic preganglionic**
    identity, same **rostrocaudal topography**, same
    **functional subsets** (vasomotor, sudomotor, pilomotor,
    cardiopulmonary, visceral, adrenal medullary).

*   **IPSILATERAL OUTFLOW (the canonical autonomic laterality
    pattern):** The right lateral horn's **preganglionic
    axons** project **ipsilaterally** — via the **right
    ventral root** → **right white ramus communicans** →
    **right sympathetic chain** — to the **right sympathetic
    chain**, the **right prevertebral ganglia** (via the
    **right splanchnic nerves**), and the **right adrenal
    medulla**. **The right lateral horn projects to the right
    targets, NOT the left.** This is **different** from the
    **crossed** pattern of the **spinothalamic tract** (which
    crosses at the cord level) — the **sympathetic outflow
    is uncrossed** at the cord level. **The laterality
    fact** — **uncrossed sympathetic outflow** — is the
    **canonical autonomic laterality principle** for the
    lateral horn.

*   **Midline Coordination (Functional Bilateral Integration):**
    Despite the **ipsilateral outflow**, the left and right
    lateral horns are **functionally coordinated** at every
    segment by **descending supraspinal input** (from the
    **hypothalamus** and **RVLM**) and **crossing
    propriospinal fibers**. **The sympathetic system is
    bilaterally integrated at the supraspinal level** — the
    **left and right lateral horns are functionally
    coordinated**, even though each projects
    **ipsilaterally**. Consumers must **not** treat the right
    lateral horn as **functionally isolated** — the
    **supraspinal coordination** makes the **sympathetic
    system bilateral** in its effect, despite the
    **ipsilateral cord-level projection**.

*   **Functional Symmetry (NO Cortical-Style Lateralization):**
    The left and right lateral horns are **functionally
    symmetric** — same **sympathetic modalities**, same
    **T1–L2 distribution**, same **cholinergic identity**.
    There is **no left/right functional asymmetry** in the
    lateral horn that would warrant a **cortical-style
    lateralization warning**. Consumers must **not** import a
    **cortical lateralization warning** into the lateral
    horn.

*   **NO SLEA Warning of their own:** The right lateral horn
    is **SLEA-FREE** — it carries **no SLEA warning**.
    Consumers must **not** import the **SLEA warning** into
    the right lateral horn.

**A consumer that assumes "right lateral horn = left lateral
horn" will be structurally correct** for the **basic
organization** — but they must **not** assume a **crossed
output pattern**. The **ipsilateral (uncrossed) outflow** is
the **canonical autonomic laterality fact** — **not** a
cortical-style functional lateralization, and **not** a
crossed pattern like the spinothalamic tract.

Design Contract
---------------
*   **No side effects on import.** Pure namespace.
*   **AUTONOMIC gray matter — NOT sensory or somatic motor.**
    The right lateral horn is the **right autonomic** gray
    matter (a column within lamina VII, T1–L2) — **NOT** the
    **dorsal horn** (sensory) or the **ventral horn**
    (somatic motor).
*   **SEGMENTALLY RESTRICTED — T1–L2 ONLY.** The right lateral
    horn **exists only at T1–L2**. There is **no right lateral
    horn** at C1–C8, L3–L5, S1–S5, or Co1. The **sacral
    parasympathetic** nucleus (S2–S4) is **NOT** a "sacral
    lateral horn" — the phrase is **imprecise**; the
    **lateral horn** is **canonically T1–L2 sympathetic
    only**.
*   **THE RIGHT LATERAL HORN IS THE RIGHT IML — SYNONYMS, NOT
    SIBLINGS.** "**Lateral horn**" (gross anatomy) and
    "**intermediolateral cell column / IML**"
    (cytoarchitecture) are **the same structure**. A
    consumer must **not** treat them as **separate
    structures**.
*   **CHOLINERGIC PREGANGLIONIC — NOT noradrenergic
    postganglionic.** The right lateral horn neurons release
    **acetylcholine**; the postganglionic sympathetic neurons
    release **norepinephrine** (except **sudomotor**, which
    is **cholinergic postganglionic**). "**Sympathetic =
    noradrenergic**" is **postganglionic only** — the
    **lateral horn is cholinergic**.
*   **No cross-hemisphere imports.** Right side only.
*   **No cross-region or cross-system imports.** This
    module does **not** import from
    ``.../spinal_cord/gray_matter/right/dorsal_horn/``,
    ``.../spinal_cord/gray_matter/right/ventral_horn/``,
    ``.../spinal_cord/gray_matter/right/intermediate_gray/``
    (if wired), ``.../spinal_cord/gray_matter/right/
    gray_commissure/`` (if wired),
    ``.../spinal_cord/white_matter/right/lateral_column/``,
    ``.../peripheral_nervous_system/autonomic/sympathetic_chain/right/``,
    ``.../peripheral_nervous_system/autonomic/prevertebral_ganglia/``,
    ``.../endocrine/adrenal_medulla/right/`` (if wired),
    ``.../diencephalon/hypothalamus/``,
    ``.../brainstem/...`` (RVLM, NTS, PAG), or any other
    container. The right lateral horn's relationships to
    the **dorsal horn** (sensory sibling), the **ventral
    horn** (motor sibling), the **intermediate gray**
    (lamina VII — including **Clarke's column**, the
    **sacral parasympathetic** nucleus, and **Onuf's**
    nucleus), the **gray commissure** (lamina X), the
    **lateral column** (white matter — lateral
    near-homograph), the **lateral corticospinal** and
    **spinothalamic** tracts (white matter — lateral
    near-homographs), the **right sympathetic chain**, the
    **right prevertebral ganglia**, the **right adrenal
    medulla**, the **central autonomic network**
    (hypothalamus, PAG, NTS, RVLM), and the **right
    ventral root** (the exit pathway) are documented as
    **prose and boundary data**, not as structural parents
    or children.
*   **No hormone imports.** Dependency DAG unchanged:
    ``chemicals_hormones → memory → brainparts``.
*   **Leaf module — no structural children.** The **T1–L2
    segmental restriction**, the **topographic
    subsets** (vasomotor, sudomotor, pilomotor,
    cardiopulmonary, visceral, adrenal medullary), and the
    **rostrocaudal topography** are documented as **prose**,
    not as sub-modules. Consumers must not assume any exist
    as children; resolve segmental-level detail through
    the references (Pick, 1970; Janig, 2006; Watson et
    al., 2009).
*   **AUTONOMIC HORN — NOT the dorsal horn (sensory), NOT
    the ventral horn (motor).** The **canonical horn
    orientation mnemonic** — **dorsal = sensory; lateral =
    autonomic (T1–L2 only); ventral = motor** — is the
    **single most important boundary**.
*   **NOT the intermediate gray as a WHOLE — the lateral
    horn is a SUBSET of lamina VII.** The **lateral horn
    is only the IML** — the **intermediate gray** also
    contains **Clarke's column**, the **sacral
    parasympathetic** nucleus, **Onuf's** nucleus, and
    other lamina VII cell groups.
*   **NOT Clarke's column — the HIGHEST-RISK SIBLING.**
    Same **lamina VII**, same **T1–L2** segments,
    **anatomically adjacent** (Clarke's column is **medial**
    to the IML) — but **functionally opposite**
    (proprioception vs. sympathetic).
*   **NOT the sacral parasympathetic nucleus.** The
    **"sacral lateral horn"** terminology in some clinical
    texts is **imprecise** — the **lateral horn is
    canonically T1–L2 sympathetic only**; the **sacral
    parasympathetic nucleus** (S2–S4) is in the **sacral
    intermediate gray**.
*   **NOT Onuf's nucleus.** Onuf's is **somatic motor**
    (sphincter), S2–S4 — **NOT autonomic**, **NOT lateral
    horn**.
*   **NOT the sympathetic chain, prevertebral ganglia, or
    adrenal medulla.** Those are **PNS / neuroendocrine**
    targets — **the lateral horn is the CNS source**.
*   **NOT the lateral column / lateral funiculus, the
    lateral corticospinal tract, or the spinothalamic
    tract.** Those are **white-matter** structures in the
    **lateral funiculus** — the **lateral horn is gray
    matter** (lamina VII).
*   **NOT the gray commissure or the anterior white
    commissure.** Those are **midline crossing**
    structures — the **lateral horn is lateralized
    preganglionic output**.
*   **NOT the ventral root.** The ventral root is the
    **exit pathway** — the **lateral horn is the CNS
    source**.
*   **NOT the central autonomic network (CAN).** The
    **hypothalamus / PAG / NTS / RVLM** are **higher-order
    autonomic regulators** — the **lateral horn is the
    spinal preganglionic output**.
*   **NOT a single uniform population — TOPOGRAPHIC AND
    FUNCTIONAL HETEROGENEITY.** The **rostrocaudal
    topography** (T1 → head; T2–T6 → upper trunk; T7–T12
    → lower trunk / viscera; L1–L2 → lower limb / pelvis)
    and the **functional subsets** (vasomotor, sudomotor,
    pilomotor, cardiopulmonary, visceral, adrenal
    medullary) are **prose**, not structural children.
*   **SLEA-FREE — no extended-amygdala relationship.** The
    right lateral horn is **not** an extended-amygdala
    component.
*   **No ``AREA_PATHS`` hop.** The right lateral horn is a
    **local leaf** under the right gray matter, not a
    cross-listed leaf.
*   **No nested cross-listing.** The right lateral horn has
    no nested dual-framing module. It is a **single
    leaf**.
*   **NO lateralization warning — only the ipsilateral
    (uncrossed) outflow pattern.** The left and right
    lateral horns are **functionally symmetric** — the
    **only laterality fact** is the **ipsilateral
    (uncrossed) sympathetic outflow** (not the crossed
    pattern of the spinothalamic tract).
*   **Structural parity with left lateral horn — strict
    mirror with NO lateralization warning.** Right and
    left lateral horn modules are **structurally
    identical** — same **leaf** status, same **T1–L2**
    segmental restriction, same **cholinergic
    preganglionic** framing, same **SLEA-free** status,
    same **no lateralization warning**.

Usage
-----
Resolve by path::

    from infrastructure.brainparts.spinal_cord.gray_matter.right import lateral_horn

Or by fully-qualified path string::

    path = (
        "spinal_cord.gray_matter.right.lateral_horn"
    )

**Do not** assume the right lateral horn exists at **all
segments**. It is **T1–L2 only** — no lateral horn at
cervical, lower-lumbar, sacral, or coccygeal levels.

**Do not** assume the right lateral horn is **separate** from
the right IML (intermediolateral cell column). They are
**the same structure** — **synonyms**, not siblings.

**Do not** assume the right lateral horn is the **right
dorsal horn** or the **right ventral horn**. The **dorsal
horn** is the **sensory** horn (laminae I–VI, pan-segmental);
the **ventral horn** is the **motor** horn (laminae
VIII–IX, pan-segmental); the **lateral horn** is the
**autonomic** horn (lamina VII, T1–L2 only).

**Do not** assume the right lateral horn is the **right
intermediate gray as a whole**. The **intermediate gray**
(lamina VII) spans **all segments** and contains
**Clarke's column**, the **sacral parasympathetic**
nucleus, **Onuf's** nucleus, and other cell groups — the
**lateral horn is only the IML component**.

**Do not** assume the right lateral horn is **Clarke's
column**. Clarke's column is **also lamina VII** and **also
T1–L2** — but it is the **proprioceptive relay** to the
**dorsal spinocerebellar tract**, **NOT** the sympathetic
source. **Same lamina, same segment, DIFFERENT STRUCTURE.**

**Do not** assume the right lateral horn is the **sacral
parasympathetic** nucleus or the **"sacral lateral horn"**.
The **lateral horn is canonically T1–L2 sympathetic only**
— the **"sacral lateral horn"** phrase in some clinical
texts is **imprecise** and refers to the **sacral
parasympathetic nucleus (S2–S4)**, a **different structure**
at **different segments** with **different function**.

**Do not** assume the right lateral horn is **Onuf's
nucleus**. Onuf's nucleus is **somatic motor**
(sphincter control, S2–S4) — **NOT autonomic**, **NOT
lateral horn**.

**Do not** assume the right lateral horn is the **right
sympathetic chain**, the **right prevertebral ganglia**, or
the **right adrenal medulla**. Those are **PNS /
neuroendocrine** structures — the **lateral horn is the CNS
source** whose preganglionic axons project to them.

**Do not** assume the right lateral horn is the **right
lateral column**, the **right lateral corticospinal tract**,
or the **right spinothalamic tract**. Those are **white
matter** in the **lateral funiculus** — the **lateral horn
is gray matter** (lamina VII). "**Lateral**" is a shared
positional prefix, **NOT a shared structure**.

**Do not** assume the right lateral horn is the **right half
of the gray commissure** or the **anterior white
commissure**. Those are **midline crossing** structures —
the **lateral horn is lateralized preganglionic output**.

**Do not** assume the right lateral horn is the **right
ventral root**. The **ventral root** is the **exit
pathway** — the **lateral horn is the CNS source**.

**Do not** assume the right lateral horn is the
**hypothalamus**, **PAG**, **NTS**, or **RVLM** — those
are **higher-order autonomic regulators** (the **central
autonomic network**). The **lateral horn is the spinal
preganglionic output**.

**Do not** assume the right lateral horn neurons are
**noradrenergic**. They are **cholinergic preganglionic** —
the **postganglionic** neurons are **noradrenergic**
(except **sudomotor**, which is cholinergic
postganglionic). "**Sympathetic = noradrenergic**" is
**postganglionic only**.

**Do not** import the **SLEA warning** into the right
lateral horn. **The right lateral horn is SLEA-FREE** — it
is **not** an extended-amygdala component.

**Do not** import a **cortical lateralization warning**
into the right lateral horn. **The left and right lateral
horns are functionally symmetric** — the **only laterality
fact** is the **ipsilateral (uncrossed) sympathetic
outflow** (right lateral horn → right sympathetic chain /
right prevertebral ganglia / right adrenal medulla).

Iterating the right lateral horn's (empty) children
(recommended consumer pattern)::

    RIGHT_LATERAL_HORN_CHILDREN = ()
    # The right lateral horn is a LEAF. The T1-L2 segmental
    # restriction, the topographic subsets (vasomotor,
    # sudomotor, pilomotor, cardiopulmonary, visceral,
    # adrenal medullary), and the rostrocaudal topography
    # are PROSE, not modules.

Reaching the right dorsal horn (recommended consumer
pattern — the SENSORY sibling)::

    # The right dorsal horn is the SENSORY gray matter —
    # laminae I-VI, pan-segmental:
    #
    #   spinal_cord.gray_matter.right.dorsal_horn
    #
    # The lateral horn is AUTONOMIC (T1-L2 only); the
    # dorsal horn is SENSORY (pan-segmental).

Reaching the right ventral horn (recommended consumer
pattern — the MOTOR sibling)::

    # The right ventral horn is the MOTOR gray matter —
    # laminae VIII-IX, pan-segmental:
    #
    #   spinal_cord.gray_matter.right.ventral_horn
    #
    # The lateral horn is AUTONOMIC; the ventral horn is
    # SOMATIC MOTOR.

Reaching the right intermediate gray (recommended consumer
pattern — the CONTAINING LAMINA, if wired)::

    # The right intermediate gray (lamina VII) is the
    # CONTAINING LAMINA that includes the lateral horn
    # (IML), Clarke's column, the sacral parasympathetic
    # nucleus, Onuf's nucleus, and other cell groups:
    #
    #   spinal_cord.gray_matter.right.intermediate_gray
    #
    # The lateral horn is a SUBSET of the intermediate gray
    # — not the whole lamina.

Reaching right Clarke's column (recommended consumer pattern
— the HIGHEST-RISK SIBLING, if wired)::

    # Clarke's column (nucleus dorsalis / nucleus
    # thoracicus posterior) is ALSO lamina VII and ALSO
    # T1-L2 — but it is the PROPRIOCEPTIVE relay to the
    # dorsal spinocerebellar tract, NOT the sympathetic
    # source:
    #
    #   spinal_cord.gray_matter.right.intermediate_gray.clarkes_column
    #
    # Same lamina, same segment, DIFFERENT STRUCTURE.
    # The lateral horn is the SYMPATHETIC IML; Clarke's
    # column is the PROPRIOCEPTIVE relay.

Reaching the right sympathetic chain (recommended consumer
pattern — the PNS near-homograph, the target)::

    # The right sympathetic chain is the PNS paravertebral
    # ganglion chain — the postganglionic target of the
    # right lateral horn's preganglionic axons:
    #
    #   peripheral_nervous_system.autonomic.sympathetic_chain.right
    #
    # The lateral horn is the CNS source; the sympathetic
    # chain is the PNS relay.

Reaching the right prevertebral ganglia (recommended
consumer pattern — the PNS near-homograph, the target)::

    # The prevertebral ganglia (celiac, superior mesenteric,
    # inferior mesenteric, aorticorenal) are PNS structures
    # — the targets of the right splanchnic nerves:
    #
    #   peripheral_nervous_system.autonomic.prevertebral_ganglia
    #
    # The lateral horn is the CNS source; the prevertebral
    # ganglia are the PNS relay.

Reaching the right adrenal medulla (recommended consumer
pattern — the neuroendocrine target, if wired)::

    # The right adrenal medulla is the neuroendocrine
    # modified sympathetic ganglion — innervated DIRECTLY
    # by the right splanchnic nerves from the lateral horn:
    #
    #   endocrine.adrenal_gland.right.medulla
    #
    # The lateral horn is the CNS source; the adrenal
    # medulla is the neuroendocrine target.

Reaching the central autonomic network (recommended
consumer pattern — the higher-order regulators)::

    # The central autonomic network (hypothalamus, PAG,
    # NTS, RVLM) is the higher-order autonomic regulator
    # — the lateral horn is the SPINAL PREGANGLIONIC
    # OUTPUT downstream of the CAN:
    #
    #   ...diencephalon.hypothalamus
    #   ...midbrain.periaqueductal_gray
    #   ...hindbrain.medulla.nucleus_tractus_solitarius
    #   ...hindbrain.medulla.rostral_ventrolateral_medulla
    #
    # The CAN is the integrator; the lateral horn is the
    # final CNS output.

Reaching the SLEA components (recommended consumer
pattern — NOTE the right lateral horn is NOT included)::

    # The SLEA continuum includes the central nucleus (in
    # the amygdala) and the BNST, ventral pallidum, and
    # nucleus accumbens (wired elsewhere). It does NOT
    # include the right lateral horn:
    #
    #   ...medial_temporal_lobe.amygdala.central_nucleus
    #   ...extended_amygdala.stria_terminalis.bed_nucleus_of_stria_terminalis
    #   ...basal_ganglia.globus_pallidus.ventral_pallidum
    #   ...basal_ganglia.striatum.ventral_striatum.nucleus_accumbens
    #
    # The right lateral horn is SLEA-FREE.

Segmental / functional detail (not wired — consult
references)::

    # The right lateral horn's segmental topography is
    # PROSE, not modules:
    #   T1     -> head / upper limb (pupil, eyelid, sweat)
    #   T2-T6  -> upper trunk / cardiopulmonary
    #   T7-T12 -> lower trunk / abdominal viscera;
    #             splanchnic outflow; adrenal medullary
    #   L1-L2  -> lower limb / pelvis
    #
    # Functional subsets (topographically overlapping):
    #   vasomotor    -> blood vessels (noradrenergic
    #                   postganglionic)
    #   sudomotor    -> sweat glands (CHOLINERGIC
    #                   postganglionic — exception)
    #   pilomotor    -> arrector pili (noradrenergic
    #                   postganglionic)
    #   cardiopulmonary -> heart, lungs (noradrenergic)
    #   visceral     -> splanchnic (noradrenergic)
    #   adrenal medullary -> chromaffin cells (direct
    #                        preganglionic synapse — the
    #                        exception to the two-neuron
    #                        chain)
    #
    # Do not attempt to resolve these as sub-paths.

Bilateral iteration (recommended consumer pattern)::

    for side in ("left", "right"):
        lh_path = f"spinal_cord.gray_matter.{side}.lateral_horn"
        # resolve lh_path through the memory/recall layer

References
----------
*   **Sympathetic preganglionic neurons — the definitive
    reference:** Janig, W. (2006). *The Integrative Action
    of Autonomic Systems: Neurobiological and Clinical
    Aspects of Autonomic Regulation*. Springer. (The
    definitive autonomic neurobiology text — includes the
    IML / lateral horn organization, cholinergic
    preganglionic, and target-organ specificity.)
*   **Autonomic nervous system — the standard reference:**
    Pick, J. (1970). *The Autonomic Nervous System:
    Morphological, Comparative, Clinical and Surgical
    Aspects*. Lippincott. (The classic anatomical reference
    for the sympathetic preganglionic column — IML /
    lateral horn.)
*   **Spinal cord anatomy — the definitive text / atlas:**
    Watson, C., Paxinos, G., Kayalioglu, G. (2009). *The
    Spinal Cord: A Christopher and Dana Reeve Foundation
    Text and Atlas*. Elsevier. (The standard reference for
    horns, laminae, and the lateral horn / IML.)
*   **Spinal cord — Gray's Anatomy:** Standring, S. (2020).
    *Gray's Anatomy: The Anatomical Basis of Clinical
    Practice*, 42nd ed. Elsevier.
*   **Autonomic dysreflexia:** Teasell, R.W., Arnold,
    J.M., Krassioukov, A., Delaney, G.A. (2000).
    "Cardiovascular consequences of loss of supraspinal
    control of the sympathetic nervous system after
    spinal cord injury." *Archives of Physical Medicine
    and Rehabilitation* 81:506–516. (The canonical
    autonomic dysreflexia reference — the T6 watershed.)
*   **Spinal cord injury — autonomic consequences:**
    Hulsebosch, C.E. (2002). "Recent advances in
    pathophysiology and treatment of spinal cord
    injury." *Trends in Neurosciences* 25:114–119.
*   **Horner's syndrome:** Martin, T.J. (2018). "Horner
    syndrome, urticaria, and facial angioedema." In:
    *Bradley's Neurology in Clinical Practice*, 8th
    ed. (The three-neuron Horner's syndrome pathway —
    the lateral horn as the central / first-order
    neuron.)
*   **IML and autonomic failure — MSA:** Benarroch,
    E.E. (2007). "Autonomic nervous system involvement
    in multiple system atrophy." In: *Multiple System
    Atrophy* (Wenning, G.K., et al., eds.). (The IML /
    lateral horn degeneration in MSA.)
*   **Complex regional pain syndrome:** Marinus, J.,
    Moseley, G.L., Birklein, F., et al. (2011).
    "Clinical features and pathophysiology of complex
    regional pain syndrome." *Lancet Neurology*
    10:637–648. (The canonical CRPS review — including
    sympathetically maintained pain and the autonomic
    contributions.)
*   **Sympathetic chain and adrenal medulla:** Kandel,
    E.R., Schwartz, J.H., Jessell, T.M., Siegelbaum,
    S.A., Hudspeth, A.J. (2013). *Principles of Neural
    Science*, 5th ed. McGraw-Hill. (The autonomic
    nervous system — including the adrenal medulla as
    the modified sympathetic ganglion with direct
    preganglionic innervation.)
*   **Ross syndrome and Harlequin syndrome:** Shin,
    R.K., Galetta, S.L., Ting, T.Y., Armstrong, K.,
    Bird, S.J. (2000). "Ross syndrome plus: beyond
    Horner's, harlequin, and Holmes-Adie." *Neurology*
    55:1841–1846. (The rare sudomotor subdisorders —
    lateral horn sudomotor outflow.)
*   **SLEA (contrast — the right lateral horn is not
    included):** Alheid, G.F., Heimer, L. (1988). "New
    perspectives in basal forebrain organization of
    special relevance for neuropsychiatric disorders."
    *Neuroscience* 27:1–39. (SLEA continuum — BNST,
    central nucleus, ventral pallidum, nucleus
    accumbens; NOT the right lateral horn.)
*   **Standard spinal cord neuroanatomy:** Brodal, A.
    (2010). *The Central Nervous System: Structure and
    Function*, 4th ed. (Spinal cord lateral horn in
    overview.)
*   NeuroNames — Lateral horn of spinal cord (right);
    FMA — Lateral horn of spinal cord (right member).
"""