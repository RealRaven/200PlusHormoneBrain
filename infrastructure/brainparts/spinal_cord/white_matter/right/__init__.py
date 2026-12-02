"""
infrastructure.brainparts.spinal_cord.white_matter.right
=========================================================

Anatomical Hierarchy
--------------------
::

    brainparts
    └── spinal_cord
        └── white_matter
            └── right   <-- THIS MODULE

**Primary synonym:** Right spinal cord white matter; right spinal
white; the **right half** of the **tract-bearing** outer neural
tissue of the cord; the **right funicular** tissue; the **right
myelinated-axon** tissue of the cord.
**Cytoarchitectonic designation:** **Not a Brodmann area.**
White matter has **no cytoarchitectonic classification** —
there are **no cell bodies** in white matter, so the
**Brodmann / Rexed** schemes **do not apply**. The right white
matter is **classified by TRACT** — the **right funiculi**
(dorsal, lateral, ventral) and the **named right tracts**
(right dorsal column, right spinothalamic, right lateral
corticospinal, etc.). The **funiculi** and **tracts** are
documented as **prose** or as **prospective structural
children** — see *Structural children* and *Funiculus / Tract
Composition*.
**Part of:** The **white_matter** container — the **right
half** of the **outer neural tissue** of the cord,
**surrounding the right gray matter**, **enclosed by** the
**right pia mater**, and **structurally contiguous** with the
**left white matter** through the **anterior white
commissure** and the **posterior white commissure**.
**Structural parent:** ``.../spinal_cord/white_matter/`` →
**direct child** of the white_matter container. **The
structural sibling is ``left``**
(``.../spinal_cord/white_matter/left/``).
**Structural children (PROSPECTIVE — verify against the
tree):** The **right funiculi** — **dorsal_funiculus** (right
dorsal column), **lateral_funiculus** (right lateral
corticospinal, spinothalamic, rubrospinal, spinocerebellar,
and other tracts), **ventral_funiculus** (right anterior
corticospinal, ventral spinothalamic, vestibulospinal,
reticulospinal, tectospinal). If the tree wires the
**funiculi** as structural children, each funiculus module
then wires its **named tracts** as structural children
(presumably). If the tree wires the **named tracts** directly
under `right/` (without an intermediate funicular level), or
wires the **commissures** (anterior / posterior white
commissure) as children, this section needs correction. The
**canonical** subdivision is the **funiculi**.
**Boundary status (NOT the left white matter — but the two
are MIDLINE-CONTIGUOUS through the anterior and posterior
white commissures):** **Boundary case — the right white matter
is NOT the left white matter, but the two are STRUCTURALLY
CONTIGUOUS through the anterior white commissure and the
posterior white commissure at every segment.** The **left
white matter** (``.../spinal_cord/white_matter/left/``) is
the **left half** of the **tract-bearing** tissue. **They
are DIFFERENT HALVES** — but they are **not fully
independent** structures in the way the **left and right
cerebral hemispheres** (connected only by the **corpus
callosum**) are. The **anterior white commissure** — the
**white-matter crossing** ventral to the gray commissure —
**carries the crossing fibers** of the **spinothalamic** and
**anterior corticospinal** systems **from the right half to
the left half** (and vice versa); the **posterior white
commissure** — a **small** crossing just **ventral to the
dorsal columns** — **carries a smaller set of crossing
fibers**. The **left and right white matter are
physically joined** at the midline by these commissures. This
is the **most consequential structural fact** about the right
white matter — see *Laterality / Midline Notes*.
**Boundary status (NOT the anterior white commissure or the
posterior white commissure — the commissures are the MIDLINE
bands that JOIN the two halves):** **Boundary case — the
right white matter is NOT the anterior white commissure and
NOT the posterior white commissure.** The **anterior white
commissure** is the **white-matter crossing** in the ventral
cord where the **spinothalamic** and **anterior
corticospinal** fibers **cross the midline**; the
**posterior white commissure** is a **small** crossing just
**ventral to the dorsal columns**. **Both are COMMISSURAL
components** of the **midline** — they **join the left and
right white matter** and **carry the crossing fibers**
between them. The **right white matter** (here) is the
**right half** of the tract-bearing tissue. **Depending on
the tree**, the commissures may be **wired as separate
structures** (``.../spinal_cord/white_matter/
anterior_white_commissure/`` and ``.../posterior_white_
commissure/``) — **verify against the tree** — or documented
as **prose**. Consumers must **not** conflate the **right
white matter** with the **commissures** — the **commissures
are the midline**; the **right white matter** is the **right
lateralized** half.
**Boundary status (NOT the right gray matter — the SIBLING
tissue type at the cord level):** **Boundary case — the right
white matter is NOT the right gray matter.** The **right gray
matter** (``.../spinal_cord/gray_matter/right/``) is the
**inner** tissue of the right cord half — **neuronal cell
bodies**, **dendrites**, **synapses**, and **unmyelinated /
thinly myelinated** fibers, organized into the **right horns**
and **right Rexed laminae**. The **right white matter** (here)
is the **outer** tissue — **myelinated axons** in the **right
funiculi** forming the **right ascending and descending
tracts**. **They are DIFFERENT TISSUE TYPES** — the **right
white matter** contains the **long-distance axons** (the
**tracts**); the **right gray matter** contains the
**neurons** (and the **synapses**). Consumers must **not**
conflate the two — the **right white matter is OUTER** and
the **right gray matter is INNER** — see *Boundary status —
the WHITE-OUTER / GRAY-INNER inversion*.
**Boundary status (NOT the cerebral cortex white matter — the
organization is INVERTED):** **Boundary case — the right
spinal cord white matter is NOT the right cerebral cortex
white matter.** Both are **white matter** (myelinated
axons), but their **structural organization is INVERTED**:
*   **Right cerebral cortex** — **gray matter OUTER** (the
    right cortical ribbon) and **white matter INNER** (the
    right subcortical white matter).
*   **Right spinal cord** — **gray matter INNER** (the right
    horns around the right half of the central canal) and
    **white matter OUTER** (the right funiculi).
**The right spinal white matter is NOT a subcortical
white-matter mass** — it is a **peripheral sheath** of
myelinated axons **surrounding the right gray matter**.
Consumers must **not** import the **cortical gray-outside /
white-inside pattern** into the right spinal cord — the
**cord inverts it**.
**Boundary status (NOT the right basal ganglia white matter,
the right cerebellar white matter, or the right cerebral
white-matter tracts — different structures):** **Boundary
case — the right spinal cord white matter is NOT the right
basal ganglia white matter (right internal capsule, right
external capsule), the right cerebellar white matter (right
arbor vitae), or the right cerebral white-matter tracts
(right corpus callosum, right association fibers).** Those
are **different anatomical structures** in **different CNS
divisions** — the **right internal capsule** and **right
corpus callosum** are **forebrain** white-matter structures;
the **right cerebellar white matter** is a **hindbrain**
structure. "**White matter**" is a **tissue-type descriptor**
— it does **not** make these structures the same. Consumers
must **not** conflate the right spinal cord white matter with
**any other right-sided white-matter structure** — the **right
spinal white matter** is the **right half of the segmental
ascending / descending tract** tissue of the cord.
**Boundary status (NOT the right dorsal horn, right ventral
horn, right lateral horn, or right half of the gray
commissure — those are GRAY matter):** **Boundary case — the
right white matter is NOT the right dorsal horn, right
ventral horn, right lateral horn, or right half of the gray
commissure.** Those are **gray-matter** structures —
**neuronal cell bodies** within the right cord's **inner**
tissue. The **right white matter** (here) is the **outer**
tissue — **myelinated axons** surrounding the right gray
matter. Consumers must **not** conflate the **right white
matter** (outer, axons) with the **right horns / laminae**
(inner, cell bodies).
**Boundary status (NOT the right dorsal column, right
spinothalamic tract, right lateral corticospinal tract, or
any other single right white-matter tract — the tracts are
COMPONENTS of the right white matter):** **Boundary case —
the right white matter is NOT the right dorsal column, the
right spinothalamic tract, the right lateral corticospinal
tract, or any other single right white-matter tract.** The
**right dorsal column** (in the right dorsal funiculus) is
the **ascending** fine touch / vibration / conscious
proprioception pathway; the **right spinothalamic tract**
(in the right lateral funiculus) is the **ascending** pain
/ temperature pathway (from the **left** dorsal horn); the
**right lateral corticospinal tract** (in the right lateral
funiculus) is the **descending** motor pathway (from the
**left** motor cortex). These are **fiber tracts WITHIN the
right white matter** — **components**, not the whole right
white matter. The **right white matter** (here) is the
**container** that **contains** the right tracts. **The
right tracts are documented as prose at this level, or as
prospective structural children of the right funiculi** —
**verify against the tree**. Consumers must **not** conflate
the **right white matter** with any single **right tract** —
the **tracts are components**; the **right white matter is
the container**.
**Boundary status (NOT a single right funiculus — the
funiculi are COMPONENTS of the right white matter):**
**Boundary case — the right white matter is NOT the right
dorsal funiculus, the right lateral funiculus, or the right
ventral funiculus.** The **right dorsal funiculus**
(containing the right dorsal column), the **right lateral
funiculus** (containing the right lateral corticospinal,
spinothalamic, rubrospinal, spinocerebellar, and other
tracts), and the **right ventral funiculus** (containing the
right anterior corticospinal, ventral spinothalamic,
vestibulospinal, reticulospinal, and tectospinal tracts) are
**regional subdivisions** of the right white matter —
**components**, not the whole. The **right white matter**
(here) is the **container** that **contains** the right
funiculi. Consumers must **not** conflate the **right white
matter** with any single **right funiculus** — the
**funiculi are components**; the **right white matter is the
container**.
**Boundary status (NOT the central canal or the CSF — the
canal is a MIDLINE fluid space WITHIN the gray matter):**
**Boundary case — the right white matter is NOT the central
canal or the CSF.** The **central canal** is the
**CSF-filled ependymal-lined space** at the **center of the
gray matter** — the **caudal continuation** of the
ventricular system. **The canal is a MIDLINE structure** —
it is **shared** between the left and right gray matter,
**not** a property of the right half alone. The **right
white matter** (here) is the **right half** of the outer
neural tissue. **The canal may be wired as a separate
structure** (``.../spinal_cord/central_canal/``) — **verify
against the tree** — or documented as **prose**. Consumers
must **not** conflate the **right white matter** with the
**central canal** — the **canal** is a **midline fluid
space**; the **right white matter** is the **right
lateralized neural tissue**.
**Boundary status (NOT the meninges — the coverings are
separate structures):** **Boundary case — the right white
matter is NOT the right meninges.** The **meninges** —
**right dura mater**, **right arachnoid mater**, **right pia
mater** — are the **connective-tissue coverings** of the
right cord. The **right white matter** is the **right outer
neural tissue** **enclosed by** the **right pia mater** (the
innermost meningeal layer). Consumers must **not** conflate
the **right white matter** (neural tissue) with the **right
meninges** (connective-tissue coverings) — the **meninges**
are the **coverings**; the **right white matter** is the
**outer neural tissue**.
**Boundary status (NOT the right spinal nerves, right DRGs,
or right sympathetic chain — those are PNS):** **Boundary
case — the right white matter is NOT the right spinal
nerves, the right dorsal root ganglia (DRGs), or the right
sympathetic chain.** Those are **peripheral nervous system
(PNS)** structures — the **right spinal nerves** and **right
DRGs** are **outside** the cord, and the **right sympathetic
chain** is **bilateral to the vertebral column**. The
**right white matter** is **central nervous system (CNS)** —
the **right dorsal root** and **right ventral root** are the
**PNS-CNS transition zone**. The **right dorsal root**
enters the **right dorsal horn** (gray matter) and
**collateral branches into the right dorsal column** (white
matter); the **right ventral root** exits from the **right
ventral horn** (gray matter). Consumers must **not** conflate
the **right white matter** (CNS) with the **right PNS
structures** that **interface** with it.
**Boundary status (NOT a single uniform region — REGIONAL,
FUNICULAR, and TRACT-LEVEL heterogeneity):** **Boundary
case — the right white matter is NOT a single uniform
region.** The right white matter varies **regionally**:
*   **Right cervical** — the **largest white-matter volume**
    in the right cord half (the most ascending /
    descending fibers — all right tracts from the sacral
    and lumbar levels have accumulated).
*   **Right thoracic** — **intermediate** right white-matter
    volume.
*   **Right lumbar** — **smaller** right white-matter volume
    (fewer ascending fibers from the sacral levels; the
    right corticospinal and right dorsal column tracts have
    already terminated).
*   **Right sacral** — the **smallest** right white-matter
    volume (only the tracts that **terminate** at or
    **originate** from the right sacral cord remain).
**And funicular-level** — the **right dorsal funiculus**
contains the **right dorsal column** (ascending); the
**right lateral funiculus** contains the **right lateral
corticospinal, spinothalamic, rubrospinal,
spinocerebellar, and other tracts** (mixed ascending and
descending); the **right ventral funiculus** contains the
**right anterior corticospinal, ventral spinothalamic,
vestibulospinal, reticulospinal, and tectospinal tracts**.
**And tract-level** — the **asymmetry of the tracts**
(some ascending, some descending, some crossed, some
uncrossed) is the **functional heterogeneity** of the
right white matter.
Consumers must **not** treat the right white matter as a
**single uniform region** — it is a **regionally,
funicularly, and tract-level heterogeneous** tissue.
**Boundary status (NOT a SLEA component — the right spinal
cord white matter is outside the extended amygdala):**
**Boundary case — the right spinal cord white matter is
SLEA-FREE.** The **SLEA continuum** includes the **central
nucleus** (amygdala), the **BNST**, the **ventral
pallidum**, and the **nucleus accumbens** — all
**forebrain** structures. The **right spinal cord white
matter** is the **right half of the segmental tract tissue**
of the cord — it is **not** an extended-amygdala
component, and it carries **no SLEA warning**. Consumers
must **not** import the SLEA warning into the right white
matter.

Overview
--------
The right spinal cord white matter is the **right half** of the
**outer, tract-bearing** tissue of the cord — the **right
myelinated-axon** tissue that **surrounds the right gray
matter**, is **enclosed by the right pia mater**, and is
**structurally contiguous** with the **left white matter**
through the **anterior white commissure** and the **posterior
white commissure**. It is a **structural child** of the
**white_matter** container, **sibling** to the **left white
matter**, and it is the **right CNS substrate** of **right
ascending sensory transmission** (right dorsal column, right
spinothalamic, right spinocerebellar), **right descending
motor transmission** (right lateral corticospinal, right
anterior corticospinal, right rubrospinal, right
vestibulospinal, right reticulospinal, right tectospinal),
and the **right propriospinal** local / intersegmental
coordination.

**The right white matter is NOT the left white matter — but
the two are MIDLINE-CONTIGUOUS through the anterior and
posterior white commissures.** This is the **most
consequential structural fact** about the right white matter.
Unlike the **left and right cerebral hemispheres**
(connected only by the **corpus callosum**), the **left and
right white matter** are **physically joined** at every
segment by the **anterior white commissure** (the crossing
fibers of the spinothalamic and anterior corticospinal
systems) and the **posterior white commissure** (a smaller
crossing). The **left-right functional integration** at
every segment is a **direct anatomical fact**, not a
long-range connection. Consumers must **not** treat the
left and right white matter as **structurally independent**
— but they must **also not** collapse them into a **single
structure**. The **right white matter is the right half of a
single midline-contiguous tissue**.

**The right white matter is OUTER, the right gray matter is
INNER — the OPPOSITE of the cerebral cortex.** The **right
cerebral cortex** has **gray matter outside** (the right
cortical ribbon) and **white matter inside** (the right
subcortical white matter). The **right spinal cord inverts
this** — **white matter is OUTER** (the right funiculi) and
**gray matter is INNER** (the right horns around the right
half of the central canal). Consumers must **not** import
the **cortical gray-outside / white-inside pattern** into
the right spinal cord.

**The right white matter contains ASCENDING and DESCENDING
tracts — the long-distance highways of the CNS.** The
**right ascending** tracts (**right dorsal column, right
spinothalamic, right spinocerebellar, right spinoreticular,
right spinomesencephalic**) carry **sensory** information
**from the right cord UP to the brain** (or, for some
crossed tracts, **from the left cord** — see *Laterality
Notes*); the **right descending** tracts (**right lateral
corticospinal, right anterior corticospinal, right
rubrospinal, right vestibulospinal, right reticulospinal,
right tectospinal**) carry **motor** commands **from the
brain DOWN to the right cord**. The **right white matter**
is the **right fiber infrastructure** that connects the
right cord to the brain and to itself.

**The right white matter is NOT a single uniform region —
it is REGIONALLY, FUNICULARLY, and TRACT-LEVEL
heterogeneous.** The **right cervical** white matter has
the **largest volume** (the most accumulated ascending /
descending fibers); the **right sacral** white matter has
the **smallest volume** (only the tracts that terminate /
originate at the right sacral cord remain). The **right
dorsal funiculus** (right dorsal column), **right lateral
funiculus** (mixed ascending / descending), and **right
ventral funiculus** (right ventral tracts) are
**functionally distinct regions**. The **individual right
tracts** differ in **direction** (ascending vs.
descending), **crossing** (crossed vs. uncrossed), and
**function** (sensory vs. motor vs. proprioceptive).

**The right white matter is a CNS structure — NOT the
PNS.** The **right spinal nerves**, **right DRGs**, and
**right sympathetic chain** are **PNS** structures that
**interface** with the right cord at the **right dorsal and
ventral rootlets** — the **CNS-PNS transition zone**.
Consumers must **not** conflate the **right white matter**
(CNS) with the **right PNS structures** that **interface**
with it.

**The right white matter is SLEA-FREE.** It is the **right
half of the segmental tract tissue** of the cord — not an
extended-amygdala component, and it carries **no SLEA
warning**.

Funiculus / Tract Composition (prose or prospective
structural children)
-----------------------------------------------------------------
The right white matter is **subdivided** into **three right
funiculi** (dorsal, lateral, ventral) — each containing
**named right tracts**. The funiculi and tracts are
documented as **prose** or as **prospective structural
children** — **verify against the tree**:

*   **Right dorsal funiculus** — the **right dorsal column**
    — the **ascending** fine touch / vibration / conscious
    proprioception pathway. Contains the **right fasciculus
    gracilis** (medial — right lower limb / lower body —
    the **right sacral and lower lumbar** levels' fibers)
    and the **right fasciculus cuneatus** (lateral — right
    upper limb / upper body — the **right T6 and above**
    levels' fibers).

*   **Right lateral funiculus** — a **mixed** ascending /
    descending region:
    - **Right lateral corticospinal tract** — **descending**
      motor (from the **left** motor cortex — the
      **crossed** component).
    - **Right spinothalamic tract** — **ascending** pain /
      temperature (from the **left** dorsal horn — the
      **crossed** component).
    - **Right rubrospinal tract** — **descending** motor
      (from the **left** red nucleus — the **crossed**
      component — flexor bias).
    - **Right dorsal spinocerebellar tract** —
      **ascending** unconscious proprioception (from the
      **right** Clarke's column in the **right** lamina
      VII — the **uncrossed** component).
    - **Right ventral spinocerebellar tract** —
      **ascending** unconscious proprioception (from
      **left spinal border cells** in the **left** ventral
      horn region — the **crossed-then-crossed-back**
      component).
    - **Right spinoreticular tract** — **ascending**
      arousal / autonomic.
    - **Right spinomesencephalic tract** — **ascending**
      PAG — pain modulation.

*   **Right ventral funiculus** — the right ventral tracts:
    - **Right anterior corticospinal tract** —
      **descending** motor (the **~10% uncrossed**
      component — from the **right** motor cortex — the
      **uncrossed** component).
    - **Right ventral spinothalamic tract** —
      **ascending** pain / temperature (from the **left**
      dorsal horn — the **crossed** component).
    - **Right vestibulospinal tract** — **descending**
      motor (from the **right** vestibular nuclei —
      postural tone).
    - **Right reticulospinal tract** — **descending**
      motor (from the **right** brainstem reticular
      formation — axial tone, locomotion).
    - **Right tectospinal tract** — **descending** motor
      (from the **right** superior colliculus —
      orienting head / neck movements).

*   **Right contribution to the anterior white commissure**
    — the **right-originating** fibers that **cross to the
    left** (the **right** spinothalamic projection neurons
    → **left** spinothalamic tract; the **right** anterior
    corticospinal component → **left** anterior
    corticospinal tract). **A component of the right white
    matter's contribution to the midline**, not a right
    funiculus.

*   **Right contribution to the posterior white commissure**
    — a **small** white-matter crossing **ventral** to the
    dorsal columns. **A component of the right white
    matter's contribution to the midline**, not a right
    funiculus.

**These right funiculi, right tracts, and right commissural
contributions are prose or prospective structural
children.** If the tree wires the **right funiculi** as
structural children, consumers iterate **dorsal_funiculus /
lateral_funiculus / ventral_funiculus** (each funiculus
module then wires its **named right tracts**). If the tree
wires the **right tracts** directly under `right/`,
consumers iterate the **named tracts**. **Verify against
the tree.** The **canonical** subdivision is the
**funiculi** — the **named tracts** are the **funicular**
subdivisions. Consumers that need **tract-level**
resolution should consult the references (Watson et al.,
2009; Brodal, 2010), not the tree.

Function in the Human Brain
---------------------------
The right white matter's functions are **right
long-distance axonal transmission** — **right ascending
sensory, right descending motor, and right propriospinal
intersegmental**:

*   **Right Ascending Sensory Transmission (Right Cord →
    Brain):** The **right dorsal column** (right dorsal
    funiculus) carries **right fine touch, vibration, and
    conscious proprioception** from the **right primary
    afferents** to the **right medulla** (right nucleus
    gracilis / cuneatus). The **right spinothalamic tract**
    (right lateral and ventral funiculi) carries **left
    pain and temperature** from the **left dorsal horn**
    to the **right thalamus** (VPL) → **right
    somatosensory cortex**. The **right spinocerebellar
    tracts** (right lateral funiculus) carry **right
    unconscious proprioception** to the **right
    cerebellum**.

*   **Right Descending Motor Transmission (Brain → Right
    Cord):** The **right lateral corticospinal tract**
    (right lateral funiculus) carries **left-sided
    voluntary motor** commands from the **left motor
    cortex** to the **right ventral horn** motor neurons
    — the **crossed component**. The **right anterior
    corticospinal tract** (right ventral funiculus)
    carries **right-sided voluntary motor** commands from
    the **right motor cortex** to the **right medial
    motor column** — the **uncrossed component**. The
    **right rubrospinal tract** (right lateral funiculus)
    carries **left flexor-biased** motor commands from
    the **left red nucleus**. The **right vestibulospinal
    tract** (right ventral funiculus) carries **right
    postural tone** from the **right vestibular nuclei**.
    The **right reticulospinal tract** (right ventral
    funiculus) carries **right axial tone and locomotion**
    from the **right brainstem reticular formation**. The
    **right tectospinal tract** (right ventral funiculus)
    carries **right orienting head / neck** commands from
    the **right superior colliculus**.

*   **Right Propriospinal Intersegmental Coordination:**
    The **right propriospinal fibers** — short
    intersegmental axons in the **right lateral and
    ventral funiculi** — **connect adjacent right
    segments** and **coordinate right multisegmental
    reflexes and locomotor pattern generation** (the
    **crossing propriospinal fibers** coordinate the left
    and right **CPGs**).

*   **NOT a neuronal cell body region, NOT a synaptic
    integration region, NOT a higher-order processing
    center.** The right white matter is **right axonal
    transmission tissue** — **NOT** the **right gray
    matter** (neurons and synapses), **NOT** the **right
    cortex** (higher-order processing), and **NOT** the
    **right basal ganglia** or **right cerebellum**
    (motor coordination). The **right white matter** is
    the **right fiber infrastructure** — the **right
    long-distance highways** — between the right cord and
    the brain, and between right cord segments.

**The unifying theme:** the right white matter is the
**right half of the outer, tract-bearing** tissue of the
cord — the **right ascending / descending / propriospinal**
fiber infrastructure that connects the right cord to the
brain and to itself. It is **SLEA-free**, **CNS**, and
**NOT the PNS** — and it **inverts the cerebral cortex's
gray-outside / white-inside organization**.

Associated Disorders
--------------------
The right white matter has **strong, named clinical
associations** — **multiple sclerosis**, **ALS**,
**subacute combined degeneration**, and **spinal cord
injury** are the canonical associations:

*   **Multiple Sclerosis (Demyelinating — the canonical
    white-matter disorder):** **Demyelinating plaques** in
    the **right white-matter tracts** — producing **right
    sensory / motor / autonomic** deficits **by tract**
    (right corticospinal, right dorsal column, right
    spinothalamic). **Right cervical cord** is a
    **common site**. **The right white matter is the
    canonical target tissue** of MS.

*   **Amyotrophic Lateral Sclerosis (ALS — the canonical
    motor-tract degeneration):** **Upper and lower motor
    neuron** degeneration — **right corticospinal tract**
    (right lateral column, white matter) and **right
    ventral horn** (alpha motor neurons, gray matter) —
    producing **progressive weakness, atrophy, and
    spasticity**. **The right corticospinal tract (white
    matter) is the right upper motor neuron component**
    of ALS — **"lateral sclerosis"** refers to the
    **hardening (sclerosis) of the lateral corticospinal
    tracts** (left and right) in the white matter.

*   **Subacute Combined Degeneration (Vitamin B12
    deficiency — the canonical combined-tract disorder):**
    **Vitamin B12 deficiency** produces **demyelination**
    of the **right dorsal column** (loss of
    proprioception / vibration → sensory ataxia, Romberg
    sign) and the **right lateral corticospinal tract**
    (spastic weakness, Babinski sign) — the
    **"combined"** refers to the **two white-matter
    tracts** involved. **The right white matter is the
    canonical target tissue** of B12 deficiency
    (alongside the left).

*   **Tabes Dorsalis (Dorsal Column — the canonical
    dorsal-column disorder):** **Neurosyphilis**-related
    **right dorsal column** degeneration — producing
    **impaired proprioception / vibration**, **sensory
    ataxia**, and the **Romberg sign**. **The right
    dorsal column (white matter) is the primary
    degeneration site** in tabes (the right dorsal root
    is also involved).

*   **Spinal Cord Injury (Traumatic — tract-specific
    deficits by level and pattern):** **Traumatic injury**
    produces **right tract-specific deficits** by
    **level** and **pattern**:
    - **Central cord syndrome** — **right corticospinal**
      and **right spinothalamic** deficits, **greater
      upper than lower limbs** (the right cervical
      corticospinal fibers for the upper limb are
      **more medial** — closer to the right gray matter
      — so they are **more vulnerable** in a central
      cord contusion).
    - **Brown-Séquard syndrome** — **right hemisection**
      produces **ipsilateral (right)** corticospinal and
      dorsal column deficits and **contralateral
      (left)** spinothalamic deficits.
    - **Anterior cord syndrome** — **right corticospinal
      and right spinothalamic** deficits with **right
      dorsal column sparing** (the anterior cord is
      supplied by the **anterior spinal artery**; the
      right dorsal column is supplied by the **right
      posterior spinal artery**).
    - **Posterior cord syndrome** — **right dorsal
      column** deficits with **right corticospinal and
      right spinothalamic sparing** (rare — the
      posterior cord is supplied by the **right
      posterior spinal artery**).
    **The right white-matter tracts** determine the
    **right tract-level deficit pattern** in each
    syndrome.

*   **Leukodystrophies (Hereditary white-matter disorders
    — the canonical genetic white-matter diseases):**
    **Metachromatic leukodystrophy** (arylsulfatase A
    deficiency), **Krabbe disease**
    (galactocerebrosidase deficiency),
    **adrenoleukodystrophy** (ABCD1 mutation), and
    **Pelizaeus-Merzbacher disease** (PLP1 mutation) are
    **hereditary white-matter disorders** — **myelin**
    abnormalities producing **progressive motor and
    cognitive decline**. **The right spinal cord white
    matter** is **involved** in several of these
    (especially **adrenoleukodystrophy** and **Krabbe**).

*   **B12 / Copper / Nitrous Oxide Toxicity (Subacute
    Combined Degeneration — nutritional / toxic
    white-matter disorders):** Beyond **B12 deficiency**,
    **copper deficiency** and **chronic nitrous oxide**
    exposure produce **subacute combined degeneration**-
    like syndromes — **right dorsal column and right
    corticospinal tract** involvement. **The right white
    matter** is a **primary target tissue**.

*   **HIV Vacuolar Myelopathy (Vacuolar myelopathy —
    the canonical HIV-related white-matter disorder):**
    **HIV** produces **vacuolar degeneration** of the
    **right lateral and right dorsal white-matter
    tracts** — **spastic weakness, sensory ataxia, and
    bladder dysfunction** — the **right spinal cord white
    matter** is a **primary site**.

*   **NOT the substrate for the following:** The right
    white matter is **not** the substrate for
    **Parkinson's disease** (SNc), **Huntington's
    disease** (striatum), **Alzheimer's disease**
    (hippocampus, nucleus basalis), **Kluver-Bucy
    syndrome** (amygdala), or **progressive supranuclear
    palsy** (SNr / STN). Its clinical relevance is
    **right tract-mediated** — **sensory, motor,
    autonomic, and proprioceptive** — with **multiple
    sclerosis, ALS, and subacute combined degeneration**
    as the **canonical** right-white-matter associations.

Laterality / Midline Notes
--------------------------
This is the **right** white matter module. The right white
matter is **bilaterally symmetric** with the left in its
**basic organization** — and it carries **NO
lateralization warning** — but the **midline-contiguity**
and the **per-tract crossing patterns** are **distinctive**
and **must be documented**:

*   **Midline-Contiguous, Bilaterally Symmetric:** The
    right white matter is **structurally symmetric** with
    the left white matter in its **basic funicular
    organization** — same **dorsal / lateral / ventral
    funiculi**, same **named tracts**. **BUT** the two
    halves are **physically joined** at every segment by
    the **anterior white commissure** and the **posterior
    white commissure** — they are **not structurally
    independent** in the way the **left and right
    cerebral hemispheres** (connected only by the
    corpus callosum) are. Consumers must **not** treat
    the left and right white matter as **fully
    independent** structures — but they must **also not**
    collapse them into **one structure**.

*   **Per-Tract Crossing Patterns (the canonical
    cord-white laterality facts — SIX patterns):** The
    right white matter's **named tracts** each have their
    **own laterality pattern**:
    - **Right dorsal column** — **UNCROSSED in the
      cord** — carries **right** fine touch / vibration
      / conscious proprioception from the **right
      primary afferents** (right DRG) to the **right
      medulla** (right nucleus gracilis / cuneatus).
      Crosses in the **medulla** (internal arcuate
      fibers → right medial lemniscus → right VPL →
      right somatosensory cortex).
    - **Right spinothalamic tract** — **CROSSED in the
      cord** (at the anterior white commissure, at the
      segment of entry) — carries **left** pain /
      temperature from the **left dorsal horn** (left
      laminae I and V projection neurons). The **right
      spinothalamic tract originates from the LEFT
      dorsal horn**.
    - **Right lateral corticospinal tract** —
      **CROSSED at the medulla** — carries
      **left-sided** voluntary motor commands from the
      **left motor cortex** (the left lateral
      corticospinal tract crossed at the medullary
      decussation into the **right** lateral
      corticospinal tract). The **right lateral
      corticospinal tract originates from the LEFT
      motor cortex**.
    - **Right anterior corticospinal tract** —
      **UNCROSSED in the cord** — carries
      **right-sided** voluntary motor commands from
      the **right motor cortex** (the **~10%**
      uncrossed component). The **right anterior
      corticospinal tract originates from the RIGHT
      motor cortex**.
    - **Right dorsal spinocerebellar tract** —
      **UNCROSSED in the cord** — carries **right**
      unconscious proprioception from the **right
      Clarke's column** (right lamina VII) to the
      **right cerebellum** (via the **right inferior
      cerebellar peduncle**).
    - **Right ventral spinocerebellar tract** —
      **DOUBLE-CROSSED** — crosses in the **cord**
      (from the **left** spinal border cells →
      **right** ventral spinocerebellar tract) and
      crosses **back** in the **cerebellum** (to the
      **left** cerebellum). The **net laterality** is
      **ipsilateral** to the **original** source
      (left spinal border cells → left cerebellum),
      but the **tract itself** in the right cord
      carries the **left-originating** fibers.
    **The laterality patterns are mixed** — **each
    tract has its own crossing pattern**. Consumers
    must **not** assume a single "right-white
    laterality" pattern — **six distinct patterns**
    are documented above.

*   **Functional Symmetry (NO Cortical-Style
    Lateralization):** The left and right white matter
    are **functionally symmetric** — same **tracts**,
    same **crossing patterns**, same **functional
    systems**. There is **no left/right functional
    asymmetry** in the white matter that would warrant
    a **cortical-style lateralization warning**. The
    **handedness lateralization** is at the **cortical**
    level, where the **right motor cortex** controls
    the **left hand** via the **crossed lateral
    corticospinal tract** — the **white matter itself**
    is **functionally symmetric**. Consumers must **not**
    import a **cortical lateralization warning** into
    the right white matter.

*   **NO SLEA Warning of their own:** The right white
    matter is **SLEA-FREE** — it carries **no SLEA
    warning**. Consumers must **not** import the **SLEA
    warning** into the right white matter.

**A consumer that assumes "right white matter = left
white matter" will be structurally correct** for the
**basic funicular organization** — but they must **not**
treat the two halves as **structurally independent** (the
**commissures** join them), and they must **not** assume
a **single laterality pattern** (**six distinct patterns**
are documented above). The **midline-contiguity** and the
**per-tract crossing patterns** are the **distinctive
laterality facts** of the right white matter — not a
**cortical-style lateralization**.

Design Contract
---------------
*   **No side effects on import.** Pure namespace.
*   **OUTER TISSUE of the RIGHT cord half — enclosing the
    right gray matter.** The right white matter is
    **right-outer** (the right funiculi) — the **inverse**
    of the right cerebral cortex's gray-outside /
    white-inside organization.
*   **MIDLINE-CONTIGUOUS with the left white matter —
    NOT a freestanding right half.** The **anterior white
    commissure** and the **posterior white commissure**
    join the two halves at every segment. Consumers must
    **not** treat the left and right white matter as
    **fully independent** — but they must **also not**
    collapse them into **one structure**. The **right
    white matter is the right half of a single
    midline-contiguous tissue**.
*   **No cross-hemisphere imports.** Right side only.
*   **No cross-tissue-type or cross-system imports.**
    This module does **not** import from
    ``.../spinal_cord/white_matter/left/``,
    ``.../spinal_cord/gray_matter/``,
    ``.../spinal_cord/central_canal/`` (if wired),
    ``.../cerebral_hemispheres/right/subcortical/...``
    (the right subcortical white matter),
    ``.../hindbrain/cerebellum/right/`` (if wired),
    ``.../peripheral_nervous_system/``, or any other
    container. The right white matter's relationships
    to the **left white matter** (sibling —
    midline-contiguous), the **right gray matter**
    (sibling tissue type), the **anterior / posterior
    white commissures** (midline joining structures),
    the **central canal** (midline fluid space), the
    **right funiculi** (prospective children), the
    **right tracts** (prose or prospective children of
    the funiculi), the **right spinal nerves / right
    DRGs / right sympathetic chain** (PNS interface),
    the **right meninges** (coverings), and the **right
    cortical / subcortical / cerebellar white-matter
    structures** (internal capsule, corpus callosum,
    arbor vitae) are documented as **prose and
    boundary data**, not as structural parents or
    children.
*   **No hormone imports.** Dependency DAG unchanged:
    ``chemicals_hormones → memory → brainparts``.
*   **Container module — structural children
    (PROSPECTIVE).** The **right funiculi** —
    **dorsal_funiculus**, **lateral_funiculus**,
    **ventral_funiculus** — are the **canonical**
    structural children. **Verify against the tree**
    — if the tree wires the **right named tracts**
    directly under `right/` or the **commissures** at
    the top level, this section needs correction.
*   **WHITE MATTER — NOT the right gray matter.** The
    **right white matter** contains **long-distance
    axons** (the right tracts); the **right gray
    matter** contains **neurons and synapses**.
    Consumers must **not** conflate the two.
*   **WHITE-OUTER / GRAY-INNER — the OPPOSITE of the
    right cerebral cortex.** The **cord inverts** the
    **cortical gray-outside / white-inside**
    organization.
*   **NOT the right cerebral cortex white matter, the
    right basal ganglia white matter, the right
    cerebellar white matter, or the right cerebral
    white-matter tracts.** "**White matter**" is a
    **tissue-type descriptor** — it does **not** make
    these structures the same.
*   **NOT the anterior white commissure or the
    posterior white commissure.** The commissures are
    the **midline** that **joins** the two halves —
    the **right white matter** is the **right
    lateralized** half. If the commissures are wired
    as **separate structures**, the right white matter
    **excludes** them.
*   **NOT the central canal.** The canal is a
    **midline CSF space** — the **right white matter**
    is the **right lateralized neural tissue**.
*   **NOT the right dorsal horn, right ventral horn,
    right lateral horn, or right half of the gray
    commissure.** Those are **gray-matter**
    structures.
*   **NOT any single right tract.** The **right dorsal
    column**, **right spinothalamic tract**, **right
    lateral corticospinal tract**, and other **right
    tracts** are **components** of the right white
    matter, not the whole.
*   **NOT any single right funiculus.** The **right
    dorsal, right lateral, and right ventral funiculi**
    are **components** of the right white matter, not
    the whole.
*   **NOT the right meninges.** The **right meninges**
    are the **coverings**; the **right white matter**
    is the **enclosed neural tissue**.
*   **NOT the right spinal nerves, right DRGs, or
    right sympathetic chain.** Those are **right PNS**
    structures — the **right white matter** is
    **CNS**.
*   **SEGMENTAL — NOT a single uniform region.** The
    **right cervical, right thoracic, right lumbar, and
    right sacral** white matter are **functionally
    distinct** (cervical > thoracic > lumbar >
    sacral volume gradient) — consumers must **not**
    treat the right white matter as a **uniform
    relay**.
*   **NOT functionally lateralized — only per-tract
    crossing patterns.** The left and right white
    matter are **functionally symmetric**. There is
    **no cortical-style lateralization** (no
    verbal / semantic / visuospatial
    lateralization). The **only laterality facts**
    are the **per-tract crossing patterns**
    (documented above — six patterns).
*   **SLEA-FREE — no extended-amygdala relationship.**
    The right white matter is **right segmental tract
    tissue** — **not** an extended-amygdala
    component.
*   **No ``AREA_PATHS`` hop.** The right white matter
    is a **local container** under the white_matter
    container, not a cross-listed leaf.
*   **No nested cross-listing.** The right white
    matter has no nested dual-framing module. It is
    a **container**.
*   **Structural parity with left white matter —
    strict mirror with NO lateralization warning.**
    The right and left white matter modules are
    **structurally identical** in their **funicular
    organization** — same **right / left funiculi**,
    same **right / left tracts**, same **SLEA-free**
    status, same **no lateralization warning**.
    The **midline-contiguity** via the
    **commissures** is **documented in both
    modules** — it is a **shared structural fact**,
    not a **right-only** or **left-only** feature.

Usage
-----
Resolve by path::

    from infrastructure.brainparts.spinal_cord.white_matter import right

Or by fully-qualified path string::

    path = (
        "spinal_cord.white_matter.right"
    )

**Do not** assume the right white matter is the **left
white matter**. The two are **different halves** — but
they are **midline-contiguous** through the **anterior
and posterior white commissures**. Do **not** treat them
as **fully independent** structures, and do **not**
collapse them into **one structure**.

**Do not** assume the right white matter is the **right
gray matter**. The **right gray matter** is the **inner**
tissue (**neuronal cell bodies** — the right horns and
laminae); the **right white matter** is the **outer**
tissue (**myelinated axons** — the right funiculi and
tracts).

**Do not** assume the right white matter is **any single
right tract** — the **right dorsal column**, **right
spinothalamic tract**, **right lateral corticospinal
tract**, and other **right tracts** are **components** of
the right white matter, not the whole.

**Do not** assume the right white matter is **any single
right funiculus** — the **right dorsal**, **right lateral**,
and **right ventral funiculi** are **components** of the
right white matter, not the whole.

**Do not** assume the right white matter is the
**anterior white commissure** or the **posterior white
commissure**. Those are **midline** structures that
**join** the two halves — the **right white matter** is
the **right lateralized** half.

**Do not** assume the right white matter is the **right
cerebral cortex white matter**, the **right basal ganglia
white matter**, the **right cerebellar white matter**, or
the **right cerebral white-matter tracts**.
"**White matter**" is a **tissue-type descriptor** — it
does **not** make these structures the same.

**Do not** assume the right white matter is the **right
dorsal horn**, **right ventral horn**, **right lateral
horn**, or **right half of the gray commissure**. Those
are **gray-matter** structures.

**Do not** assume the right white matter is the **right
meninges**, **central canal**, **CSF**, **right spinal
nerves**, **right DRGs**, or **right sympathetic chain**.
Those are **coverings, fluid spaces, or PNS structures**
— the **right white matter** is the **enclosed CNS
neural tissue**.

**Do not** import the **SLEA warning** into the right
white matter. **The right white matter is SLEA-FREE** —
it is **not** an extended-amygdala component.

**Do not** import a **cortical lateralization warning**
into the right white matter. **The left and right white
matter are functionally symmetric** — there is **no**
verbal / semantic / visuospatial / cortical-style
lateralization in the white matter. The **only
laterality facts** are the **per-tract crossing
patterns** (documented above — six patterns: right
dorsal column uncrossed in the cord; right spinothalamic
crossed in the cord; right lateral corticospinal crossed
at the medulla; right anterior corticospinal uncrossed;
right dorsal spinocerebellar uncrossed; right ventral
spinocerebellar double-crossed).

Iterating the right white matter's (PROSPECTIVE)
structural children (recommended consumer pattern —
verify against the tree)::

    RIGHT_WHITE_MATTER_CHILDREN = (
        "dorsal_funiculus",
        "lateral_funiculus",
        "ventral_funiculus",
    )
    # These are the CANONICAL funicular subdivisions of the
    # right white matter. If the tree wires the right NAMED
    # TRACTS directly under right/ (without an intermediate
    # funicular level) or the COMMISSURES at the top level,
    # this tuple needs correction — but the FUNICULI are the
    # canonical functional subdivision, and the consumer must
    # iterate them regardless of the structural wiring.

Reaching the left white matter (recommended consumer
pattern — the SIBLING half)::

    # The left white matter is the LEFT half of the
    # midline-contiguous outer tissue — joined to the right
    # by the anterior and posterior white commissures:
    #
    #   spinal_cord.white_matter.left
    #
    # The left and right white matter are MIDLINE-CONTIGUOUS
    # (not fully independent) through the commissures.

Reaching the right gray matter (recommended consumer
pattern — the SIBLING tissue type)::

    # The right gray matter is the INNER tissue of the right
    # cord half — neuronal cell bodies in the right horns
    # and laminae:
    #
    #   spinal_cord.gray_matter.right
    #
    # The right white matter is the OUTER tissue; the right
    # gray matter is the INNER.

Reaching the anterior white commissure (recommended
consumer pattern — the MIDLINE joining structure — if
wired)::

    # The anterior white commissure is the MIDLINE
    # white-matter crossing in the ventral cord where the
    # spinothalamic and anterior corticospinal fibers
    # cross the midline:
    #
    #   spinal_cord.white_matter.anterior_white_commissure
    #
    # Verify against the tree — the anterior white
    # commissure may be a separate structure OR documented
    # as prose within the left/right white matter modules.

Reaching the posterior white commissure (recommended
consumer pattern — the MIDLINE joining structure — if
wired)::

    # The posterior white commissure is the small MIDLINE
    # white-matter crossing just ventral to the dorsal
    # columns:
    #
    #   spinal_cord.white_matter.posterior_white_commissure
    #
    # Verify against the tree.

Reaching the central canal (recommended consumer pattern
— if wired as a separate structure)::

    # The central canal is the CSF-filled ependymal-lined
    # MIDLINE space at the center of the gray matter:
    #
    #   spinal_cord.central_canal
    #
    # Verify against the tree — the canal may be wired as
    # a separate structure or documented as PROSE within
    # the gray_matter modules.

Reaching the right spinal nerves (recommended consumer
pattern — the PNS interface)::

    # The right spinal nerves are PNS structures that
    # emerge from the right cord half via the right dorsal
    # and ventral roots — the right dorsal root enters the
    # right dorsal horn (gray matter) and the right dorsal
    # column (white matter), and the right ventral root
    # exits the right ventral horn (gray matter):
    #
    #   peripheral_nervous_system.spinal_nerves.right
    #
    # The right white matter is CNS; the right spinal
    # nerves are PNS. The right dorsal and ventral rootlets
    # are the transition zone.

Reaching the right DRGs (recommended consumer pattern —
the PNS sensory ganglia)::

    # The right DRGs contain the right primary sensory
    # neuron cell bodies whose central axons ENTER the
    # right dorsal horn (gray matter) and the right dorsal
    # column (white matter):
    #
    #   peripheral_nervous_system.dorsal_root_ganglia.right
    #
    # The right DRG is PNS; the right dorsal horn and right
    # dorsal column are CNS.

Reaching the SLEA components (recommended consumer
pattern — NOTE the right white matter is NOT included)::

    # The SLEA continuum includes the central nucleus (in
    # the amygdala) and the BNST, ventral pallidum, and
    # nucleus accumbens (wired elsewhere). It does NOT
    # include the right spinal cord white matter:
    #
    #   ...medial_temporal_lobe.amygdala.central_nucleus
    #   ...extended_amygdala.stria_terminalis.bed_nucleus_of_stria_terminalis
    #   ...basal_ganglia.globus_pallidus.ventral_pallidum
    #   ...basal_ganglia.striatum.ventral_striatum.nucleus_accumbens
    #
    # The right white matter is SLEA-FREE.

Funiculus / tract detail (not wired at this level —
consult references or the funicular modules)::

    # The right white matter's funiculi and tracts are
    # PROSE (or prospective structural children of the
    # right funiculi):
    #   right dorsal funiculus   -> right dorsal column
    #                               (fasciculus gracilis +
    #                               cuneatus)
    #   right lateral funiculus  -> right lateral
    #                               corticospinal,
    #                               spinothalamic,
    #                               rubrospinal, dorsal +
    #                               ventral spinocerebellar,
    #                               spinoreticular,
    #                               spinomesencephalic
    #   right ventral funiculus  -> right anterior
    #                               corticospinal, ventral
    #                               spinothalamic,
    #                               vestibulospinal,
    #                               reticulospinal,
    #                               tectospinal
    #
    # Do not attempt to resolve these as sub-paths of the
    # right white matter unless the tree explicitly wires
    # them.

Right regional-white detail (not wired — consult
references)::

    # The right white matter varies regionally:
    #   right cervical  -> largest white-matter volume
    #   right thoracic  -> intermediate
    #   right lumbar    -> smaller
    #   right sacral    -> smallest
    #
    # Do not attempt to resolve these as sub-paths.

Bilateral iteration (recommended consumer pattern)::

    for side in ("left", "right"):
        wm_path = f"spinal_cord.white_matter.{side}"
        # resolve wm_path through the memory/recall layer
        # NOTE: left and right are MIDLINE-CONTIGUOUS through
        # the anterior and posterior white commissures — not
        # fully independent halves.

Funiculus iteration within each side (recommended
consumer pattern — VERIFY against the tree)::

    for side in ("left", "right"):
        for funiculus in ("dorsal_funiculus",
                          "lateral_funiculus",
                          "ventral_funiculus"):
            path = f"spinal_cord.white_matter.{side}.{funiculus}"
            # resolve path through the memory/recall layer

References
----------
*   **Spinal cord anatomy — the definitive text / atlas:**
    Watson, C., Paxinos, G., Kayalioglu, G. (2009). *The
    Spinal Cord: A Christopher and Dana Reeve Foundation
    Text and Atlas*. Elsevier. (The standard reference for
    funiculi, tracts, and the white-matter organization of
    the spinal cord — left and right.)
*   **Spinal cord — Gray's Anatomy:** Standring, S.
    (2020). *Gray's Anatomy: The Anatomical Basis of
    Clinical Practice*, 42nd ed. Elsevier.
*   **Standard spinal cord neuroanatomy:** Brodal, A.
    (2010). *The Central Nervous System: Structure and
    Function*, 4th ed. (Spinal cord white matter — left
    and right funiculi and tracts — in overview.)
*   **Multiple sclerosis — the canonical white-matter
    disorder:** Compston, A., Coles, A. (2008). "Multiple
    sclerosis." *Lancet* 372:1502–1517.
*   **ALS — the canonical motor-tract degeneration:**
    Rowland, L.P., Shneider, N.A. (2001). "Amyotrophic
    lateral sclerosis." *New England Journal of Medicine*
    344:1688–1700.
*   **Subacute combined degeneration (B12 deficiency):**
    Healton, E.B., Savage, D.G., Brust, J.C., Garrett,
    T.J., Lindenbaum, J. (1991). "Neurologic aspects of
    cobalamin deficiency." *Medicine* 70:229–245.
*   **Tabes dorsalis (dorsal columns):** Adams, R.D.,
    Victor, M. (1993). *Principles of Neurology*, 5th ed.
    McGraw-Hill.
*   **Spinal cord injury — tract-specific patterns:**
    Hulsebosch, C.E. (2002). "Recent advances in
    pathophysiology and treatment of spinal cord injury."
    *Trends in Neurosciences* 25:114–119.
*   **Brown-Séquard syndrome:** Brown-Séquard, C.É. (1850).
    "De la transmission croisée des impressions sensitives
    par la moelle épinière." *Comptes Rendus de la Société
    de Biologie* 2:33–34.
*   **Leukodystrophies — the hereditary white-matter
    disorders:** van der Knaap, M.S., Valk, J. (2005).
    *Magnetic Resonance of Myelination and Myelin
    Disorders*, 3rd ed. Springer.
*   **HIV vacuolar myelopathy:** Petito, C.K., Navia,
    B.A., Cho, E.S., Jordan, B.D., George, D.C., Price,
    R.W. (1985). "Vacuolar myelopathy pathologically
    resembling subacute combined degeneration in
    patients with the acquired immunodeficiency
    syndrome." *New England Journal of Medicine*
    312:874–879.
*   **Nitrous oxide and B12/copper — the toxic subacute
    combined degeneration:** Weimann, J. (2003).
    "Toxicity of nitrous oxide." *Best Practice &
    Research Clinical Anaesthesiology* 17:47–61.
*   **Corticospinal tract — the descending motor
    pathway:** Lemon, R.N. (2008). "Descending pathways
    in motor control." *Annual Review of Neuroscience*
    31:195–218.
*   **Spinothalamic tract — the ascending pain pathway:**
    Willis, W.D., Zhang, X., Honda, C.N., Giesler, G.J.
    (2001). "A critical review of the role of the
    proposed VMpo nucleus in pain." *Journal of Pain*
    2:79–94.
*   **Dorsal column-medial lemniscus pathway:**
    Kaas, J.H. (2004). "The somatosensory system."
    In: *The Human Nervous System* (Paxinos, G., Mai,
    J.K., eds.).
*   **Ventral spinocerebellar tract — the double-crossed
    pathway:** Matsushita, M., Yaginuma, H. (1989).
    "Spinocerebellar projections from the spinal cord in
    the cat." *Journal of Comparative Neurology*
    280:396–418.
*   **Propriospinal fibers:** Bareyre, F.M.,
    Kerschensteiner, M., Raineteau, O., Mettenleiter,
    T.C., Weinmann, O., Schwab, M.E. (2004). "The
    injured spinal cord spontaneously forms a new
    intraspinal circuit in adult rats." *Nature
    Neuroscience* 7:269–277.
*   **SLEA (contrast — the right white matter is not
    included):** Alheid, G.F., Heimer, L. (1988). "New
    perspectives in basal forebrain organization of
    special relevance for neuropsychiatric disorders."
    *Neuroscience* 27:1–39. (SLEA continuum — BNST,
    central nucleus, ventral pallidum, nucleus
    accumbens; NOT the right spinal cord white matter.)
*   NeuroNames — White matter of spinal cord (right);
    FMA — White matter of spinal cord (right member).
"""