"""
infrastructure.brainparts.spinal_cord.gray_matter
==================================================

Anatomical Hierarchy
--------------------
::

    brainparts
    └── spinal_cord
        └── gray_matter   <-- THIS MODULE

**Primary synonym:** Spinal cord gray matter; spinal gray; the
**inner neural tissue** of the cord; the **Rexed gray**; the
**horn-bearing** tissue of the spinal cord.
**Cytoarchitectonic designation:** **Not a Brodmann area.** The
spinal gray matter is classified by the **Rexed laminae** (I–X) —
a **cytoarchitectonic** scheme **analogous to** (but distinct
from) the Brodmann areas of the cerebral cortex. The **horns**
(dorsal / ventral / lateral), the **Rexed laminae I–X**, and the
**gray commissure** are documented as **prose** or as **prospective
structural children** — see *Structural children* and *Horn /
Lamina Composition*.
**Part of:** The **spinal_cord** container — the **inner neural
tissue** of the cord, **surrounding the central canal**, and
**enclosed by** the **white matter** (funiculi).
**Structural parent:** ``.../spinal_cord/`` → **direct child** of
the spinal_cord container. **The structural sibling is
``white_matter``** (``.../spinal_cord/white_matter/``).
**Structural children (PROSPECTIVE — verify against the tree):**
The **horns** — **dorsal_horn** (posterior horn; sensory),
**ventral_horn** (anterior horn; motor), and (if present)
**lateral_horn** (intermediolateral cell column; T1–L2
sympathetic). If the tree wires **Rexed laminae I–X** as
structural children instead, or **regional gray matter**
(cervical_gray, thoracic_gray, etc.), or **gray_commissure**, this
section needs correction — the **horns** are the **canonical**
subdivision.
**Boundary status (NOT the white matter — the SIBLING tissue
type):** **Boundary case — the gray matter is NOT the white
matter.** The **white matter**
(``.../spinal_cord/white_matter/``) is the **outer** tissue of
the cord — **myelinated axons** in the **funiculi** (dorsal,
lateral, ventral) forming the **ascending and descending
tracts**. The **gray matter** (here) is the **inner** tissue —
**neuronal cell bodies**, **dendrites**, **synapses**, and
**unmyelinated / thinly myelinated** fibers, organized into the
**horns** and **Rexed laminae**. **They are DIFFERENT TISSUE
TYPES** — the **gray matter** contains the **neurons** (and the
**synapses**); the **white matter** contains the **long-distance
axons** (the **tracts**). Consumers must **not** conflate the
two — the **cord's gray matter is INNER** and the **white matter
is OUTER** — see *Boundary status — the GRAY-INNER / WHITE-OUTER
inversion*.
**Boundary status (NOT the cerebral cortex gray matter — the
organization is INVERTED):** **Boundary case — the spinal cord
gray matter is NOT the cerebral cortex gray matter.** Both are
**gray matter** (neuronal cell bodies), but their **structural
organization is INVERTED**:
*   **Cerebral cortex** — **gray matter OUTER** (the cortical
    ribbon) and **white matter INNER** (the subcortical white
    matter).
*   **Spinal cord** — **gray matter INNER** (the horns around
    the central canal) and **white matter OUTER** (the
    funiculi).
**The spinal cord gray matter is NOT a cortical ribbon** — it
is a **central core** of neuronal cell bodies **surrounding the
central canal**, enclosed by the white matter. Consumers must
**not** import the **cortical gray-outside / white-inside
pattern** into the spinal cord — the **cord inverts it**.
**Boundary status (NOT the basal ganglia gray matter or the
amygdala gray matter — different structures):** **Boundary
case — the spinal cord gray matter is NOT the basal ganglia gray
matter, the amygdala gray matter, or any other subcortical gray
matter.** The **basal ganglia**
(``.../basal_ganglia/``) and the **amygdala**
(``.../medial_temporal_lobe/amygdala/``) are **deep telencephalic
gray-matter structures** — **different anatomical structures**
with **different functions** (basal ganglia = motor / action
selection; amygdala = fear / emotion / salience). "**Gray
matter**" is a **tissue-type descriptor** — it does **not** make
these structures the same. Consumers must **not** conflate the
spinal cord gray matter with **any other gray-matter structure**
— the **spinal gray** is the **segmental sensory / motor /
autonomic** gray matter of the cord.
**Boundary status (NOT the cerebellar cortex gray matter — the
cerebellum is a hindbrain structure):** **Boundary case — the
spinal cord gray matter is NOT the cerebellar cortex gray
matter.** The **cerebellar cortex**
(``.../hindbrain/cerebellum/``) is a **hindbrain** structure
with its own **gray-matter cytoarchitecture** (the **molecular
layer, Purkinje cell layer, granule cell layer**). "**Gray
matter**" is a shared **tissue-type** descriptor — it does
**not** make these structures the same. Consumers must **not**
conflate the spinal cord gray matter with the **cerebellar
cortex**.
**Boundary status (NOT the central canal — the canal is a CSF
space WITHIN the gray matter):** **Boundary case — the gray
matter is NOT the central canal.** The **central canal** is the
**CSF-filled ependymal-lined space** at the **center of the
gray matter** — the **caudal continuation** of the ventricular
system. The **gray matter** (here) is the **neural tissue
surrounding** the canal. **The canal may be wired as a
separate structure** (``.../spinal_cord/central_canal/``) —
**verify against the tree** — or documented as **prose**.
Consumers must **not** conflate the **gray matter** with the
**central canal** — the **canal** is a **fluid space within**
the gray matter; the **gray matter** is the **surrounding
neural tissue**.
**Boundary status (NOT the gray commissure — the commissure is
a COMPONENT of the gray matter):** **Boundary case — the gray
matter is NOT the gray commissure.** The **gray commissure**
(**Rexed lamina X**) is the **midline band of gray matter**
**surrounding the central canal** — it **joins** the left and
right gray-matter halves and contains the **crossing fibers** of
the **anterior white commissure**'s gray counterpart. The **gray
commissure is a COMPONENT** of the gray matter, not the whole
gray matter. Consumers must **not** conflate the **gray matter**
with the **gray commissure** — the **commissure** is a **midline
band within** the gray matter.
**Boundary status (NOT a single horn — the horns are
COMPONENTS):** **Boundary case — the gray matter is NOT the
dorsal horn, the ventral horn, or the lateral horn.** The
**dorsal horn** (sensory), **ventral horn** (motor), and
**lateral horn** (intermediolateral cell column; T1–L2) are
**regional subdivisions** of the gray matter — **components**,
not the whole. The **gray matter** (here) is the **container**
that **contains** the horns. Consumers must **not** conflate
the **gray matter** with **any single horn** — the **horns**
are **components**; the **gray matter** is the **container**.
**Boundary status (NOT the Rexed laminae I–X as SEPARATE
structures — they are PROSE-level cytoarchitectonic divisions):**
**Boundary case — the gray matter is NOT "lamina I," "lamina
IX," or any single Rexed lamina.** The **Rexed laminae I–X** are
the **cytoarchitectonic** classification of the gray matter —
**prose-level** subdivisions, **not** structural children (unless
the tree wires them as such — verify). Consumers must **not**
conflate the **gray matter** with **any single lamina** — the
**laminae** are **cytoarchitectonic descriptors** of the gray
matter's **internal organization**.
**Boundary status (NOT the spinal nerves, the DRGs, or the
sympathetic chain — those are PNS):** **Boundary case — the gray
matter is NOT the spinal nerves, the dorsal root ganglia (DRGs),
or the sympathetic chain.** Those are **peripheral nervous
system (PNS)** structures — the **spinal nerves** and **DRGs**
are **outside** the cord (or at the **dorsal / ventral rootlet
transition**), and the **sympathetic chain** is **bilateral to
the vertebral column**. The **gray matter** is **central nervous
system (CNS)**. The **lateral horn** of the gray matter (T1–L2
**intermediolateral cell column**) **projects to** the sympathetic
chain, but the **chain itself is PNS**. Consumers must **not**
conflate the **gray matter** (CNS) with the **PNS structures**
that **interface** with it.
**Boundary status (NOT a single uniform region — REGIONAL and
HORN-LEVEL heterogeneity):** **Boundary case — the gray matter
is NOT a single uniform region.** The gray matter varies
**regionally**:
*   **Cervical** — the **cervical enlargement** (C5–T1) has the
    **largest gray-matter volume** (upper-limb motor / sensory
    pools).
*   **Thoracic** — the **smallest gray-matter volume** (no limb
    enlargement) plus the **lateral horn** (T1–L2 sympathetic).
*   **Lumbar** — the **lumbar enlargement** (L1–S3) has the
    **largest gray-matter volume** (lower-limb motor / sensory
    pools).
*   **Sacral** — the **sacral parasympathetic** nucleus (S2–S4)
    and **Onuf's nucleus** (S2–S4 sphincter motor).
**And horn-level**: the **dorsal horn** is **sensory**, the
**ventral horn** is **motor**, the **lateral horn** is
**autonomic** (T1–L2 only). Consumers must **not** treat the
gray matter as a **single uniform region** — it is a
**regionally and horn-level heterogeneous** tissue.
**Boundary status (NOT the SLEA continuum — the spinal cord
gray matter is outside the extended amygdala):** **Boundary
case — the spinal cord gray matter is SLEA-FREE.** The **SLEA
continuum** includes the **central nucleus** (amygdala), the
**BNST**, the **ventral pallidum**, and the **nucleus
accumbens** — all **forebrain** structures. The **spinal cord
gray matter** is the **segmental gray matter** of the cord —
it is **not** an extended-amygdala component, and it carries
**no SLEA warning**. Consumers must **not** import the SLEA
warning into the spinal cord gray matter.

Overview
--------
The spinal cord gray matter is the **inner neuronal tissue** of
the **spinal cord** — the **horn-bearing** tissue that
**surrounds the central canal** and is **enclosed by** the
**white matter** (funiculi). It is a **structural child** of the
**spinal_cord** container, **sibling** to the **white_matter**,
and it is the **CNS substrate** of **segmental sensory
integration** (dorsal horn), **motor output** (ventral horn),
**autonomic outflow** (lateral horn, T1–L2), and **local reflex
and pattern-generating circuits** (interneurons across the
horns).

**The gray matter is INNER, the white matter is OUTER — the
OPPOSITE of the cerebral cortex.** The **cerebral cortex** has
**gray matter outside** (the cortical ribbon) and **white matter
inside** (the subcortical white matter). The **spinal cord
inverts this** — **gray matter is INNER** (the horns around the
central canal) and **white matter is OUTER** (the funiculi).
This is the **most consequential organizational inversion** for
the spinal gray — consumers must **not** import the **cortical
gray-outside / white-inside pattern** into the spinal cord.

**The gray matter is NOT a single uniform region — it is
REGIONALLY and HORN-LEVEL heterogeneous.** The **cervical and
lumbar enlargements** have the **largest gray-matter volume**
(upper- and lower-limb motor / sensory pools); the **thoracic
gray matter** is the **smallest** (no limb enlargement) plus the
**lateral horn** (T1–L2 sympathetic); the **sacral gray matter**
contains the **sacral parasympathetic** nucleus and **Onuf's
nucleus**. The **dorsal horn** is **sensory**, the **ventral
horn** is **motor**, and the **lateral horn** is **autonomic**.

**The gray matter is a CNS structure — NOT the PNS.** The
**spinal nerves**, **DRGs**, and **sympathetic chain** are
**PNS** structures that **interface** with the gray matter —
the **dorsal root** enters the **dorsal horn**, the **ventral
root** exits the **ventral horn**, and the **lateral horn**
projects to the **sympathetic chain**. Consumers must **not**
conflate the **gray matter** (CNS) with the **PNS structures**
that **interface** with it.

**The gray matter is SLEA-FREE.** It is the **segmental gray
matter** of the cord — not an extended-amygdala component, and
it carries **no SLEA warning**.

Horn / Lamina Composition (prose or prospective structural
children)
-----------------------------------------------------------------
The gray matter is **subdivided** into **horns** (the canonical
regional subdivision) and **Rexed laminae I–X** (the
cytoarchitectonic subdivision) — documented as **prose** or as
**prospective structural children**:

*   **Dorsal horn** (posterior horn) — the **sensory** gray
    matter. **Rexed laminae I–VI.** Receives **primary
    afferent** input from the **dorsal root** (Aβ, Aδ, C
    fibers). Contains the **substantia gelatinosa** (lamina
    II), the **nucleus proprius** (laminae III–IV), and the
    **nucleus dorsalis / Clarke's column** (lamina VII,
    T1–L2).

*   **Ventral horn** (anterior horn) — the **motor** gray
    matter. **Rexed laminae VIII–IX.** Contains the **alpha
    motor neurons** (skeletal muscle) and **gamma motor
    neurons** (muscle spindle intrafusal fibers). Organized
    into the **medial motor column** (axial muscles) and the
    **lateral motor column** (limb muscles).

*   **Lateral horn** (intermediolateral cell column, IML) —
    **T1–L2** only. **Rexed lamina VII.** The **preganglionic
    sympathetic** neurons. The **sacral parasympathetic**
    preganglionic neurons (S2–S4) are **not** in a "lateral
    horn" — they are in the **intermediate gray** (also
    lamina VII).

*   **Intermediate gray** — **Rexed lamina VII**. Contains
    the **IML** (T1–L2), **Clarke's column** (T1–L2),
    the **sacral parasympathetic** nucleus (S2–S4), and
    **Onuf's nucleus** (S2–S4, sphincter motor).

*   **Gray commissure** — **Rexed lamina X**. The **midline
    band** of gray matter **surrounding the central canal**
    — it **joins** the left and right halves and contains
    the **crossing fibers** of the anterior white commissure's
    gray counterpart.

*   **Rexed laminae I–X** — the **cytoarchitectonic
    classification** of the gray matter (Rexed, 1952, 1954):
    - **I** — marginal zone (dorsal horn).
    - **II** — substantia gelatinosa (dorsal horn).
    - **III–IV** — nucleus proprius (dorsal horn).
    - **V–VI** — deep dorsal horn.
    - **VII** — intermediate gray (IML, Clarke's column,
      sacral parasympathetic, Onuf's).
    - **VIII–IX** — ventral horn (motor).
    - **X** — gray commissure.

**These horns and laminae are prose or prospective structural
children.** If the tree wires the **horns** as structural
children, consumers iterate **dorsal_horn / ventral_horn /
lateral_horn** (with **intermediate_gray** and **gray_commissure**
as additional children if present). If the tree wires the
**Rexed laminae** as structural children, consumers iterate
**I → X**. **Verify against the tree.** The **canonical**
subdivision is the **horns** — the **laminae** are the
**cytoarchitectonic** subdivision. Consumers that need
**lamina-level** resolution should consult the references
(Rexed, 1952, 1954; Watson et al., 2009), not the tree.

Function in the Human Brain
---------------------------
The gray matter's functions are **segmental CNS processing** —
**sensory integration, motor output, autonomic outflow, and
reflex / pattern generation**:

*   **Sensory Integration (Dorsal Horn — Laminae I–VI):** The
    **dorsal horn** receives **primary afferent** input and
    performs **local integration** — the **substantia
    gelatinosa** (lamina II) is the **gate control** site for
    **pain** (Melzack & Wall, 1965), the **nucleus proprius**
    (III–IV) relays **fine touch / proprioception** from the
    dorsal columns, and the **deep dorsal horn** (V–VI)
    receives **visceral** and **muscle** afferents.

*   **Motor Output (Ventral Horn — Laminae VIII–IX):** The
    **ventral horn** contains the **alpha motor neurons**
    (skeletal muscle) and **gamma motor neurons** (muscle
    spindle intrafusal fibers). The **medial motor column**
    innervates **axial** muscles; the **lateral motor column**
    innervates **limb** muscles. The **alpha motor neuron**
    is the **final common pathway** of motor output — the
    **lower motor neuron**.

*   **Autonomic Outflow (Lateral Horn / IML — Lamina VII,
    T1–L2):** The **intermediolateral cell column** contains
    the **preganglionic sympathetic** neurons — they project
    via the **ventral root** to the **sympathetic chain** and
    **prevertebral ganglia**. The **sacral parasympathetic**
    nucleus (S2–S4, lamina VII) provides the **pelvic**
    parasympathetic outflow.

*   **Reflex Circuits:** The **monosynaptic stretch reflex**
    (muscle spindle → Ia afferent → alpha motor neuron) and
    the **polysynaptic flexion withdrawal reflex** (nociceptor
    → dorsal horn interneuron → ventral horn motor neuron)
    are **integrated in the gray matter**. The **Renshaw
    cell** recurrent inhibition (ventral horn) is the
    **canonical** spinal inhibitory circuit.

*   **Locomotor Pattern Generation:** The **spinal central
    pattern generators (CPGs)** — networks of **propriospinal**
    interneurons in the **intermediate gray and ventral horn**
    — produce the **rhythmic alternating flexion / extension**
    of **stepping** (Dietz, 2010). The **CPGs** are the
    **gray-matter** substrate of **locomotion**.

*   **NOT a brain structure, NOT a PNS structure, NOT a
    uniform relay.** The gray matter is **segmental CNS
    tissue** — it is **NOT** the **brain** (forebrain,
    midbrain, hindbrain), **NOT** the **PNS** (nerves,
    ganglia), and **NOT** a **uniform relay** (each horn and
    each segment has **local** processing and **reflex**
    integration).

**The unifying theme:** the gray matter is the **inner,
horn-bearing neuronal tissue** of the spinal cord — the
**sensory (dorsal horn), motor (ventral horn), and autonomic
(lateral horn)** substrate of **segmental CNS processing**.
It is **SLEA-free**, **CNS**, and **NOT the PNS** — and it
**inverts the cerebral cortex's gray-outside / white-inside
organization**.

Associated Disorders
--------------------
The gray matter has **strong, named clinical associations** —
**anterior horn degeneration**, **dorsal horn dysfunction**, and
**central cord syndromes** are the canonical associations:

*   **Spinal Muscular Atrophy (SMA — anterior horn alpha motor
    neuron degeneration):** **Ventral horn alpha motor neuron**
    degeneration — producing **progressive weakness and
    atrophy** with **preserved sensation** and **preserved
    upper motor neurons** — the **canonical pure lower motor
    neuron** disorder (Crawford & Pardo, 1996).

*   **Poliomyelitis (Anterior Horn — viral motor neuron
    destruction):** **Poliovirus** destroys **ventral horn
    alpha motor neurons** — producing **asymmetric flaccid
    paralysis** with **preserved sensation** and **preserved
    upper motor neurons** — the **canonical viral motor neuron
    disorder** (Bodian, 1949).

*   **Syringomyelia (Central Cord Syndrome — gray-matter
    cavity):** A **fluid-filled cavity (syrinx)** in the
    **central gray matter** — typically **cervical** —
    produces **cape-like (suspended) pain / temperature loss**
    (the **crossing** spinothalamic fibers in the **gray
    commissure** are the **first** to be involved), with
    **preserved** dorsal column function (Melzack & Wall's
    **gate control** and the **crossing** fibers are the
    **gray-matter** key). **Associated with Chiari I
    malformation** (Milhorat, 2000).

*   **Spinal Cord Injury — Gray-Matter Component (Central Cord
    Syndrome):** The **gray matter** is the **metabolically
    most vulnerable** part of the cord — **ischemia,
    hemorrhage, and traumatic contusion** produce
    **gray-matter-predominant** injury (the **"central cord
    syndrome"** pattern — **greater upper-limb than lower-limb**
    weakness, because the **cervical** lateral corticospinal
    fibers for the **upper limb** are **more medial** — i.e.,
    **closer to the gray matter** — Hulsebosch, 2002).

*   **Tabes Dorsalis (Dorsal Column — dorsal horn / dorsal root
    degeneration):** **Neurosyphilis**-related **dorsal
    column and dorsal root** degeneration — producing
    **impaired proprioception / vibration**, **sensory
    ataxia**, and the **Romberg sign**. The **dorsal horn** is
    the **primary afferent relay** — the **degeneration** is
    the **primary afferent / dorsal column** level.

*   **Amyotrophic Lateral Sclerosis (ALS — ventral horn +
    corticospinal):** **Upper and lower motor neuron**
    degeneration — **corticospinal tract** (lateral column,
    white matter) and **ventral horn** (alpha motor neurons,
    gray matter) — producing **progressive weakness, atrophy,
    and spasticity**. The **ventral horn** is the
    **lower-motor-neuron** component of ALS (Rowland &
    Shneider, 2001).

*   **Spinal Cord Injury — Ventral Horn Sparing (the
    "sacral sparing" pattern):** In **incomplete** cord
    injuries, the **sacral** ventral horn and **Onuf's
    nucleus** (S2–S4) are **often spared** because they are
    **lateral** in the cord and the **corticospinal** fibers
    are **medial** — the **"sacral sparing"** pattern is the
    **canonical** indicator of **incomplete** injury.

*   **NOT the substrate for the following:** The spinal cord
    gray matter is **not** the substrate for **Parkinson's
    disease** (SNc), **Huntington's disease** (striatum),
    **Alzheimer's disease** (hippocampus, nucleus basalis),
    **Kluver-Bucy syndrome** (amygdala), or **progressive
    supranuclear palsy** (SNr / STN). Its clinical relevance is
    **segmental** — **anterior horn (motor), dorsal horn
    (sensory), central cord (mixed)** — with **SMA and polio**
    as the **canonical** anterior-horn associations.

Laterality / Midline Notes
--------------------------
The gray matter is a **MIDLINE-CONTIGUOUS structure with
BILATERAL SYMMETRY** — and it carries **NO warning**:

*   **Midline-Contiguous, Bilaterally Symmetric:** The gray
    matter of the **left and right halves** of the cord are
    **joined** by the **gray commissure** (lamina X) at every
    segment — the two halves are **structurally continuous**
    across the midline, not **separate** left and right
    structures. The **left and right halves** are
    **functionally integrated** — **not functionally
    lateralized** in the way the **cerebral hemispheres** are.

*   **Regional Wiring (Verify Against Tree):** The tree may
    wire the gray matter as a **container** with **horns**
    (dorsal / ventral / lateral), **Rexed laminae I–X**, or
    **regional gray matter** as structural children — the
    **canonical** subdivision is the **horns**. The
    **left / right** subdivision is **not** the standard
    cord-gray subdivision (the two halves are
    **midline-contiguous**), so the tree is **unlikely** to
    wire `left/` / `right/` under `gray_matter/` — but
    **verify**.

*   **No Lateralization Warning of their own:** The gray
    matter is **NOT** a **lateralized** structure. The
    **left and right halves** are **functionally symmetric**
    — the **descending corticospinal** fibers **cross** at
    the **medullary decussation** (so the **left cortex**
    controls the **right body**), but the **cord gray
    matter** is **functionally bilateral**. Consumers must
    **not** import a **lateralization warning** into the
    gray matter — there is **no** left/right functional
    asymmetry in the cord gray matter that would warrant one.

*   **NO SLEA Warning of their own:** The gray matter is
    **SLEA-FREE** — it carries **no SLEA warning**. Consumers
    must **not** import the **SLEA warning** into the gray
    matter.

**A consumer that assumes "the gray matter is a paired
structure" will be partially right** — the **gray commissure**
means the two halves are **anatomically contiguous** at every
segment. But the **functional** subdivision is **regional**
(cervical / thoracic / lumbar / sacral) and **horn-level**
(dorsal / ventral / lateral), not **sided**.

Design Contract
---------------
*   **No side effects on import.** Pure namespace.
*   **INNER TISSUE of the spinal cord — enclosed by white
    matter.** The gray matter is **central** (around the central
    canal) — the **inverse** of the cerebral cortex's
    gray-outside / white-inside organization.
*   **No cross-system imports.** This module does **not** import
    from ``.../spinal_cord/white_matter/``,
    ``.../spinal_cord/central_canal/`` (if wired),
    ``.../basal_ganglia/``, ``.../medial_temporal_lobe/
    amygdala/``, ``.../cortex/`` (cerebral), ``.../hindbrain/
    cerebellum/``, ``.../peripheral_nervous_system/``, or any
    other container. The gray matter's relationships to the
    **white matter** (sibling), the **central canal** (space
    within), the **gray commissure** (component), the **horns**
    (prospective children), the **Rexed laminae** (prose), the
    **spinal nerves / DRGs / sympathetic chain** (PNS
    interface), and the **other gray-matter structures** (basal
    ganglia, amygdala, cerebellar cortex) are documented as
    **prose and boundary data**, not as structural parents or
    children.
*   **No hormone imports.** Dependency DAG unchanged:
    ``chemicals_hormones → memory → brainparts``.
*   **Container module — structural children (PROSPECTIVE).**
    The **horns** — **dorsal_horn** (sensory), **ventral_horn**
    (motor), and (if present) **lateral_horn** (T1–L2
    sympathetic) — are the **canonical** structural children.
    **Verify against the tree** — if the tree wires **Rexed
    laminae I–X**, **regional gray matter**, or **gray
    commissure** at the top level, this section needs
    correction. The **Rexed laminae** are **prose** (or
    structural children if the tree wires them), **not**
    duplicate structural children.
*   **GRAY MATTER — NOT the white matter.** The **gray matter**
    contains **neurons and synapses**; the **white matter**
    contains **long-distance axons**. Consumers must **not**
    conflate the two.
*   **GRAY-INNER / WHITE-OUTER — the OPPOSITE of the cerebral
    cortex.** The **cord inverts** the **cortical gray-outside
    / white-inside** organization.
*   **NOT the cerebral cortex gray matter, the basal ganglia
    gray matter, the amygdala gray matter, or the cerebellar
    cortex gray matter.** "**Gray matter**" is a
    **tissue-type descriptor** — it does **not** make these
    structures the same.
*   **NOT the central canal.** The canal is a **CSF space
    within** the gray matter — the **gray matter** is the
    **surrounding neural tissue**. The canal may be wired as a
    **separate structure** — **verify against the tree**.
*   **NOT the gray commissure.** The commissure is a
    **component** (lamina X) — the **gray matter** is the
    **container**.
*   **NOT a single horn.** The **dorsal, ventral, and lateral
    horns** are **components** — the **gray matter** is the
    **container**.
*   **NOT a single Rexed lamina.** The **Rexed laminae I–X** are
    **cytoarchitectonic descriptors** — the **gray matter** is
    the **tissue** they classify.
*   **CNS — NOT the PNS.** The **spinal nerves, DRGs, and
    sympathetic chain** are **PNS** structures that
    **interface** with the gray matter (via the **dorsal horn,
    ventral horn, and lateral horn**). Consumers must **not**
    conflate the **gray matter** (CNS) with the **PNS
    structures**.
*   **SEGMENTAL — NOT a single uniform region.** The
    **cervical, thoracic, lumbar, and sacral** gray matter are
    **functionally distinct** — consumers must **not** treat
    the gray matter as a **uniform relay**.
*   **SLEA-FREE — no extended-amygdala relationship.** The
    gray matter is **segmental CNS tissue** — **not** an
    extended-amygdala component.
*   **No ``AREA_PATHS`` hop.** The gray matter is a
    **local container** under the spinal_cord, not a
    cross-listed leaf.
*   **No nested cross-listing.** The gray matter has no
    nested dual-framing module. It is a **container**.
*   **Laterality — midline-contiguous, bilaterally symmetric.**
    The **gray commissure** joins the left and right halves —
    they are **anatomically contiguous**, **not functionally
    lateralized**. No **lateralization warning** of their own.

Usage
-----
Resolve by path::

    from infrastructure.brainparts.spinal_cord import gray_matter

Or by fully-qualified path string::

    path = (
        "spinal_cord.gray_matter"
    )

**Do not** assume the gray matter is the **white matter**. The
**white matter** is the **outer** tissue (**myelinated axons** —
the funiculi and tracts); the **gray matter** is the **inner**
tissue (**neuronal cell bodies** — the horns and laminae).

**Do not** assume the gray matter is **any single horn** — the
**dorsal, ventral, and lateral horns** are **components** of
the gray matter, not the whole.

**Do not** assume the gray matter is the **central canal** or
the **gray commissure**. The **canal** is a **fluid space
within** the gray matter; the **commissure** is a **component**
of the gray matter.

**Do not** assume the gray matter is the **cerebral cortex gray
matter**, the **basal ganglia gray matter**, the **amygdala
gray matter**, or the **cerebellar cortex gray matter**.
"**Gray matter**" is a **tissue-type descriptor** — it does
**not** make these structures the same.

**Do not** assume the gray matter is the **spinal nerves**, the
**DRGs**, or the **sympathetic chain**. Those are **PNS**
structures that **interface** with the gray matter.

**Do not** import the **SLEA warning** into the gray matter.
**The gray matter is SLEA-FREE** — it is **not** an
extended-amygdala component.

**Do not** assume the gray matter is a **left/right lateralized
structure**. The **gray commissure** joins the two halves —
they are **anatomically contiguous** and **not functionally
lateralized** in the way the cerebral hemispheres are.

Iterating the gray matter's (PROSPECTIVE) structural children
(recommended consumer pattern — verify against the tree)::

    GRAY_MATTER_CHILDREN = (
        "dorsal_horn",
        "ventral_horn",
        # "lateral_horn",      # if present
        # "intermediate_gray", # if present
        # "gray_commissure",   # if present
    )
    # These are the CANONICAL horn subdivisions. If the tree
    # wires REXED LAMINAE (I-X) or REGIONAL gray matter
    # (cervical_gray, thoracic_gray, etc.) at the top level,
    # this tuple needs correction — but the HORNS are the
    # canonical functional subdivision, and the consumer must
    # iterate them regardless of the structural wiring.

Reaching the white matter (recommended consumer pattern — the
SIBLING tissue type)::

    # The white matter is the OUTER tissue of the cord —
    # myelinated axons in the funiculi and tracts:
    #
    #   spinal_cord.white_matter
    #
    # The gray matter is the INNER tissue; the white matter is
    # the OUTER. The two are SIBLINGS under spinal_cord.

Reaching the central canal (recommended consumer pattern — if
wired as a separate structure)::

    # The central canal is the CSF-filled ependymal-lined space
    # at the CENTER of the gray matter — the caudal continuation
    # of the ventricular system:
    #
    #   spinal_cord.central_canal
    #
    # Verify against the tree — the canal may be wired as a
    # separate structure or documented as PROSE within the
    # gray_matter module.

Reaching the spinal nerves (recommended consumer pattern — the
PNS interface)::

    # The spinal nerves (31 pairs) are PNS structures that
    # emerge from the cord via the dorsal and ventral roots —
    # the dorsal root enters the dorsal horn, the ventral root
    # exits the ventral horn:
    #
    #   peripheral_nervous_system.spinal_nerves
    #
    # The gray matter is CNS; the spinal nerves are PNS. The
    # dorsal and ventral rootlets are the transition zone.

Reaching the DRGs (recommended consumer pattern — the PNS
sensory ganglia)::

    # The dorsal root ganglia (DRGs) contain the primary
    # sensory neuron cell bodies whose central axons ENTER the
    # dorsal horn:
    #
    #   peripheral_nervous_system.dorsal_root_ganglia
    #
    # The DRG is PNS; the dorsal horn is CNS.

Reaching the sympathetic chain (recommended consumer pattern —
the PNS autonomic ganglia)::

    # The sympathetic chain (paravertebral ganglia) is a PNS
    # autonomic ganglion chain — the intermediolateral cell
    # column (T1-L2) of the GRAY MATTER projects TO it:
    #
    #   peripheral_nervous_system.autonomic.sympathetic_chain
    #
    # The gray matter's lateral horn is the CNS source; the
    # chain is the PNS relay.

Reaching the SLEA components (recommended consumer pattern —
NOTE the gray matter is NOT included)::

    # The SLEA continuum includes the central nucleus (in the
    # amygdala) and the BNST, ventral pallidum, and nucleus
    # accumbens (wired elsewhere). It does NOT include the
    # spinal cord gray matter:
    #
    #   ...medial_temporal_lobe.amygdala.central_nucleus
    #   ...extended_amygdala.stria_terminalis.bed_nucleus_of_stria_terminalis
    #   ...basal_ganglia.globus_pallidus.ventral_pallidum
    #   ...basal_ganglia.striatum.ventral_striatum.nucleus_accumbens
    #
    # The gray matter is SLEA-FREE.

Horn / Lamina detail (not wired as prose — consult references)::

    # The gray matter's horns and laminae are prose (or
    # prospective structural children if the tree wires them):
    #   dorsal_horn     -> I-VI (sensory)
    #   intermediate    -> VII (IML, Clarke's column,
    #                      sacral parasympathetic, Onuf's)
    #   ventral_horn    -> VIII-IX (motor)
    #   gray_commissure -> X (midline)
    #
    # Do not attempt to resolve the horns or laminae as
    # sub-paths unless the tree explicitly wires them.

Regional-gray detail (not wired — consult references)::

    # The gray matter varies regionally:
    #   cervical  -> cervical enlargement (C5-T1, upper limb)
    #   thoracic  -> smallest gray volume + lateral horn (T1-L2)
    #   lumbar    -> lumbar enlargement (L1-S3, lower limb)
    #   sacral    -> sacral parasympathetic (S2-S4), Onuf's
    #
    # Do not attempt to resolve these as sub-paths.

Bilateral / horn iteration (recommended consumer pattern —
VERIFY against the tree)::

    # If the tree wires HORNS as children:
    for horn in ("dorsal_horn", "ventral_horn"):
        path = f"spinal_cord.gray_matter.{horn}"
        # resolve path through the memory/recall layer

    # If the tree wires REXED LAMINAE as children:
    # for lamina in ("I", "II", "III", "IV", "V", "VI", "VII",
    #                "VIII", "IX", "X"):
    #     path = f"spinal_cord.gray_matter.{lamina}"
    #     # resolve path through the memory/recall layer

    # If the tree wires REGIONAL gray matter as children:
    # for region in ("cervical", "thoracic", "lumbar", "sacral"):
    #     path = f"spinal_cord.gray_matter.{region}"
    #     # resolve path through the memory/recall layer

References
----------
*   **Rexed laminae — the canonical cytoarchitectonic
    classification:** Rexed, B. (1952). "The cytoarchitectonic
    organization of the spinal cord in the cat." *Journal of
    Comparative Neurology* 96:414–495.
*   **Rexed laminae — the definitive atlas:** Rexed, B. (1954).
    "A cytoarchitectonic atlas of the spinal cord in the cat."
    *Journal of Comparative Neurology* 100:297–379.
*   **Spinal cord anatomy — the definitive text / atlas:**
    Watson, C., Paxinos, G., Kayalioglu, G. (2009). *The Spinal
    Cord: A Christopher and Dana Reeve Foundation Text and
    Atlas*. Elsevier. (The standard reference for horns,
    laminae, and regional organization of the gray matter.)
*   **Spinal cord — Gray's Anatomy:** Standring, S. (2020).
    *Gray's Anatomy: The Anatomical Basis of Clinical
    Practice*, 42nd ed. Elsevier.
*   **Gate control theory (dorsal horn):** Melzack, R., Wall,
    P.D. (1965). "Pain mechanisms: a new theory." *Science*
    150:971–979. (The substantia gelatinosa / dorsal horn
    gating of pain.)
*   **Spinal cord injury — gray-matter vulnerability:**
    Hulsebosch, C.E. (2002). "Recent advances in
    pathophysiology and treatment of spinal cord injury."
    *Trends in Neurosciences* 25:114–119. (The gray matter
    as the metabolically most vulnerable part of the cord;
    the central cord syndrome pattern.)
*   **Spinal cord injury — clinical / cellular:** Davidoff,
    R.A. (1996). "Cellular neurobiology of spinal cord
    injury." *Neurologic Clinics* 14:571–585.
*   **Locomotor pattern generation:** Dietz, V. (2010).
    "Behavior of spinal neurons deprived of supraspinal
    input." *Nature Reviews Neurology* 6:167–175. (Spinal
    CPGs in the intermediate gray / ventral horn.)
*   **Spinal muscular atrophy (anterior horn):** Crawford,
    T.O., Pardo, C.A. (1996). "The neurobiology of childhood
    spinal muscular atrophy." *Neurobiology of Disease*
    3:97–110.
*   **Poliomyelitis (anterior horn):** Bodian, D. (1949).
    "Histopathologic basis of clinical manifestations of
    poliomyelitis." *American Journal of Medicine*
    6:563–578.
*   **Syringomyelia (central gray):** Milhorat, T.H. (2000).
    "Classification of syringomyelia based on magnetic
    resonance imaging criteria." *Neurosurgery*
    47:1414–1424.
*   **ALS (ventral horn + corticospinal):** Rowland, L.P.,
    Shneider, N.A. (2001). "Amyotrophic lateral sclerosis."
    *New England Journal of Medicine* 344:1688–1700.
*   **Sensory mechanisms (dorsal horn):** Willis, W.D.,
    Coggeshall, R.E. (2004). *Sensory Mechanisms of the
    Spinal Cord*, 3rd ed. Kluwer / Plenum.
*   **SLEA (contrast — the gray matter is not included):**
    Alheid, G.F., Heimer, L. (1988). "New perspectives in
    basal forebrain organization of special relevance for
    neuropsychiatric disorders." *Neuroscience* 27:1–39.
    (SLEA continuum — BNST, central nucleus, ventral
    pallidum, nucleus accumbens; NOT the spinal cord gray
    matter.)
*   **Standard spinal cord neuroanatomy:** Brodal, A. (2010).
    *The Central Nervous System: Structure and Function*,
    4th ed. (Spinal cord gray matter in overview.)
*   NeuroNames — Spinal cord gray matter; FMA — Gray matter of
    spinal cord.
"""