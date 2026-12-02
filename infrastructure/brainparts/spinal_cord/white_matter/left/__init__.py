"""
infrastructure.brainparts.spinal_cord.white_matter.left
========================================================

Anatomical Hierarchy
--------------------
::

    brainparts
    └── spinal_cord
        └── white_matter
            └── left   <-- THIS MODULE

**Primary synonym:** Left spinal cord white matter; left spinal
white; the **left half** of the **tract-bearing** outer neural
tissue of the cord; the **left funicular** tissue; the **left
myelinated-axon** tissue of the cord.
**Cytoarchitectonic designation:** **Not a Brodmann area.**
White matter has **no cytoarchitectonic classification** —
there are **no cell bodies** in white matter, so the
**Brodmann / Rexed** schemes **do not apply**. The left white
matter is **classified by TRACT** — the **left funiculi**
(dorsal, lateral, ventral) and the **named left tracts**
(left dorsal column, left spinothalamic, left lateral
corticospinal, etc.). The **funiculi** and **tracts** are
documented as **prose** or as **prospective structural
children** — see *Structural children* and *Funiculus / Tract
Composition*.
**Part of:** The **white_matter** container — the **left
half** of the **outer neural tissue** of the cord,
**surrounding the left gray matter**, **enclosed by** the
**left pia mater**, and **structurally contiguous** with the
**right white matter** through the **anterior white
commissure** and the **posterior white commissure**.
**Structural parent:** ``.../spinal_cord/white_matter/`` →
**direct child** of the white_matter container. **The
structural sibling is ``right``**
(``.../spinal_cord/white_matter/right/``).
**Structural children (PROSPECTIVE — verify against the
tree):** The **left funiculi** — **dorsal_funiculus** (left
dorsal column), **lateral_funiculus** (left lateral
corticospinal, spinothalamic, rubrospinal, spinocerebellar,
and other tracts), **ventral_funiculus** (left anterior
corticospinal, ventral spinothalamic, vestibulospinal,
reticulospinal, tectospinal). If the tree wires the
**funiculi** as structural children, each funiculus module
then wires its **named tracts** as structural children
(presumably). If the tree wires the **named tracts** directly
under `left/` (without an intermediate funicular level), or
wires the **commissures** (anterior / posterior white
commissure) as children, this section needs correction. The
**canonical** subdivision is the **funiculi**.
**Boundary status (NOT the right white matter — but the two
are MIDLINE-CONTIGUOUS through the anterior and posterior
white commissures):** **Boundary case — the left white matter
is NOT the right white matter, but the two are STRUCTURALLY
CONTIGUOUS through the anterior white commissure and the
posterior white commissure at every segment.** The **right
white matter** (``.../spinal_cord/white_matter/right/``) is
the **right half** of the **tract-bearing** tissue. **They
are DIFFERENT HALVES** — but they are **not fully
independent** structures in the way the **left and right
cerebral hemispheres** (connected only by the **corpus
callosum**) are. The **anterior white commissure** — the
**white-matter crossing** ventral to the gray commissure —
**carries the crossing fibers** of the **spinothalamic** and
**anterior corticospinal** systems **from the left half to
the right half** (and vice versa); the **posterior white
commissure** — a **small** crossing just **ventral to the
dorsal columns** — **carries a smaller set of crossing
fibers**. The **left and right white matter are
physically joined** at the midline by these commissures. This
is the **most consequential structural fact** about the left
white matter — see *Laterality / Midline Notes*.
**Boundary status (NOT the anterior white commissure or the
posterior white commissure — the commissures are the MIDLINE
bands that JOIN the two halves):** **Boundary case — the left
white matter is NOT the anterior white commissure and NOT the
posterior white commissure.** The **anterior white
commissure** is the **white-matter crossing** in the ventral
cord where the **spinothalamic** and **anterior
corticospinal** fibers **cross the midline**; the
**posterior white commissure** is a **small** crossing just
**ventral to the dorsal columns**. **Both are COMMISSURAL
components** of the **midline** — they **join the left and
right white matter** and **carry the crossing fibers**
between them. The **left white matter** (here) is the **left
half** of the tract-bearing tissue. **Depending on the
tree**, the commissures may be **wired as separate
structures** (``.../spinal_cord/white_matter/
anterior_white_commissure/`` and ``.../posterior_white_
commissure/``) — **verify against the tree** — or documented
as **prose**. Consumers must **not** conflate the **left
white matter** with the **commissures** — the **commissures
are the midline**; the **left white matter** is the **left
lateralized** half.
**Boundary status (NOT the left gray matter — the SIBLING
tissue type at the cord level):** **Boundary case — the left
white matter is NOT the left gray matter.** The **left gray
matter** (``.../spinal_cord/gray_matter/left/``) is the
**inner** tissue of the left cord half — **neuronal cell
bodies**, **dendrites**, **synapses**, and **unmyelinated /
thinly myelinated** fibers, organized into the **left horns**
and **left Rexed laminae**. The **left white matter** (here)
is the **outer** tissue — **myelinated axons** in the **left
funiculi** forming the **left ascending and descending
tracts**. **They are DIFFERENT TISSUE TYPES** — the **left
white matter** contains the **long-distance axons** (the
**tracts**); the **left gray matter** contains the
**neurons** (and the **synapses**). Consumers must **not**
conflate the two — the **left white matter is OUTER** and the
**left gray matter is INNER** — see *Boundary status — the
WHITE-OUTER / GRAY-INNER inversion*.
**Boundary status (NOT the cerebral cortex white matter — the
organization is INVERTED):** **Boundary case — the left
spinal cord white matter is NOT the left cerebral cortex
white matter.** Both are **white matter** (myelinated
axons), but their **structural organization is INVERTED**:
*   **Left cerebral cortex** — **gray matter OUTER** (the
    left cortical ribbon) and **white matter INNER** (the
    left subcortical white matter).
*   **Left spinal cord** — **gray matter INNER** (the left
    horns around the left half of the central canal) and
    **white matter OUTER** (the left funiculi).
**The left spinal white matter is NOT a subcortical
white-matter mass** — it is a **peripheral sheath** of
myelinated axons **surrounding the left gray matter**.
Consumers must **not** import the **cortical gray-outside /
white-inside pattern** into the left spinal cord — the
**cord inverts it**.
**Boundary status (NOT the left basal ganglia white matter,
the left cerebellar white matter, or the left cerebral
white-matter tracts — different structures):** **Boundary
case — the left spinal cord white matter is NOT the left
basal ganglia white matter (left internal capsule, left
external capsule), the left cerebellar white matter (left
arbor vitae), or the left cerebral white-matter tracts
(left corpus callosum, left association fibers).** Those
are **different anatomical structures** in **different CNS
divisions** — the **left internal capsule** and **left
corpus callosum** are **forebrain** white-matter structures;
the **left cerebellar white matter** is a **hindbrain**
structure. "**White matter**" is a **tissue-type descriptor**
— it does **not** make these structures the same. Consumers
must **not** conflate the left spinal cord white matter with
**any other left-sided white-matter structure** — the **left
spinal white matter** is the **left half of the segmental
ascending / descending tract** tissue of the cord.
**Boundary status (NOT the left dorsal horn, left ventral
horn, left lateral horn, or left half of the gray
commissure — those are GRAY matter):** **Boundary case — the
left white matter is NOT the left dorsal horn, left ventral
horn, left lateral horn, or left half of the gray
commissure.** Those are **gray-matter** structures —
**neuronal cell bodies** within the left cord's **inner**
tissue. The **left white matter** (here) is the **outer**
tissue — **myelinated axons** surrounding the left gray
matter. Consumers must **not** conflate the **left white
matter** (outer, axons) with the **left horns / laminae**
(inner, cell bodies).
**Boundary status (NOT the left dorsal column, left
spinothalamic tract, left lateral corticospinal tract, or any
other single left white-matter tract — the tracts are
COMPONENTS of the left white matter):** **Boundary case —
the left white matter is NOT the left dorsal column, the left
spinothalamic tract, the left lateral corticospinal tract, or
any other single left white-matter tract.** The **left dorsal
column** (in the left dorsal funiculus) is the **ascending**
fine touch / vibration / conscious proprioception pathway;
the **left spinothalamic tract** (in the left lateral
funiculus) is the **ascending** pain / temperature pathway
(from the **right** dorsal horn); the **left lateral
corticospinal tract** (in the left lateral funiculus) is the
**descending** motor pathway (from the **right** motor
cortex). These are **fiber tracts WITHIN the left white
matter** — **components**, not the whole left white matter.
The **left white matter** (here) is the **container** that
**contains** the left tracts. **The left tracts are
documented as prose at this level, or as prospective
structural children of the left funiculi** — **verify
against the tree**. Consumers must **not** conflate the
**left white matter** with any single **left tract** — the
**tracts are components**; the **left white matter is the
container**.
**Boundary status (NOT a single left funiculus — the
funiculi are COMPONENTS of the left white matter):**
**Boundary case — the left white matter is NOT the left
dorsal funiculus, the left lateral funiculus, or the left
ventral funiculus.** The **left dorsal funiculus** (containing
the left dorsal column), the **left lateral funiculus**
(containing the left lateral corticospinal, spinothalamic,
rubrospinal, spinocerebellar, and other tracts), and the
**left ventral funiculus** (containing the left anterior
corticospinal, ventral spinothalamic, vestibulospinal,
reticulospinal, and tectospinal tracts) are **regional
subdivisions** of the left white matter — **components**, not
the whole. The **left white matter** (here) is the
**container** that **contains** the left funiculi.
Consumers must **not** conflate the **left white matter**
with any single **left funiculus** — the **funiculi are
components**; the **left white matter is the container**.
**Boundary status (NOT the left central canal or the CSF —
the canal is a MIDLINE fluid space WITHIN the gray matter):**
**Boundary case — the left white matter is NOT the left
central canal or the CSF.** The **central canal** is the
**CSF-filled ependymal-lined space** at the **center of the
gray matter** — the **caudal continuation** of the
ventricular system. **The canal is a MIDLINE structure** —
it is **shared** between the left and right gray matter,
**not** a property of the left half alone. The **left white
matter** (here) is the **left half** of the outer neural
tissue. **The canal may be wired as a separate structure**
(``.../spinal_cord/central_canal/``) — **verify against the
tree** — or documented as **prose**. Consumers must **not**
conflate the **left white matter** with the **central
canal** — the **canal** is a **midline fluid space**; the
**left white matter** is the **left lateralized neural
tissue**.
**Boundary status (NOT the meninges — the coverings are
separate structures):** **Boundary case — the left white
matter is NOT the left meninges.** The **meninges** — **left
dura mater**, **left arachnoid mater**, **left pia mater**
— are the **connective-tissue coverings** of the left cord.
The **left white matter** is the **left outer neural
tissue** **enclosed by** the **left pia mater** (the
innermost meningeal layer). Consumers must **not** conflate
the **left white matter** (neural tissue) with the **left
meninges** (connective-tissue coverings) — the **meninges**
are the **coverings**; the **left white matter** is the
**outer neural tissue**.
**Boundary status (NOT the left spinal nerves, left DRGs, or
left sympathetic chain — those are PNS):** **Boundary case
— the left white matter is NOT the left spinal nerves, the
left dorsal root ganglia (DRGs), or the left sympathetic
chain.** Those are **peripheral nervous system (PNS)**
structures — the **left spinal nerves** and **left DRGs**
are **outside** the cord, and the **left sympathetic chain**
is **bilateral to the vertebral column**. The **left white
matter** is **central nervous system (CNS)** — the **left
dorsal root** and **left ventral root** are the **PNS-CNS
transition zone**. The **left dorsal root** enters the
**left dorsal horn** (gray matter) and **collateral branches
into the left dorsal column** (white matter); the **left
ventral root** exits from the **left ventral horn** (gray
matter). Consumers must **not** conflate the **left white
matter** (CNS) with the **left PNS structures** that
**interface** with it.
**Boundary status (NOT a single uniform region — REGIONAL,
FUNICULAR, and TRACT-LEVEL heterogeneity):** **Boundary
case — the left white matter is NOT a single uniform
region.** The left white matter varies **regionally**:
*   **Left cervical** — the **largest white-matter volume**
    in the left cord half (the most ascending /
    descending fibers — all left tracts from the sacral
    and lumbar levels have accumulated).
*   **Left thoracic** — **intermediate** left white-matter
    volume.
*   **Left lumbar** — **smaller** left white-matter volume
    (fewer ascending fibers from the sacral levels; the
    left corticospinal and left dorsal column tracts have
    already terminated).
*   **Left sacral** — the **smallest** left white-matter
    volume (only the tracts that **terminate** at or
    **originate** from the left sacral cord remain).
**And funicular-level** — the **left dorsal funiculus**
contains the **left dorsal column** (ascending); the
**left lateral funiculus** contains the **left lateral
corticospinal, spinothalamic, rubrospinal,
spinocerebellar, and other tracts** (mixed ascending and
descending); the **left ventral funiculus** contains the
**left anterior corticospinal, ventral spinothalamic,
vestibulospinal, reticulospinal, and tectospinal tracts**.
**And tract-level** — the **asymmetry of the tracts**
(some ascending, some descending, some crossed, some
uncrossed) is the **functional heterogeneity** of the
left white matter.
Consumers must **not** treat the left white matter as a
**single uniform region** — it is a **regionally,
funicularly, and tract-level heterogeneous** tissue.
**Boundary status (NOT a SLEA component — the left spinal
cord white matter is outside the extended amygdala):**
**Boundary case — the left spinal cord white matter is
SLEA-FREE.** The **SLEA continuum** includes the **central
nucleus** (amygdala), the **BNST**, the **ventral
pallidum**, and the **nucleus accumbens** — all
**forebrain** structures. The **left spinal cord white
matter** is the **left half of the segmental tract tissue**
of the cord — it is **not** an extended-amygdala
component, and it carries **no SLEA warning**. Consumers
must **not** import the SLEA warning into the left white
matter.

Overview
--------
The left spinal cord white matter is the **left half** of the
**outer, tract-bearing** tissue of the cord — the **left
myelinated-axon** tissue that **surrounds the left gray
matter**, is **enclosed by the left pia mater**, and is
**structurally contiguous** with the **right white matter**
through the **anterior white commissure** and the **posterior
white commissure**. It is a **structural child** of the
**white_matter** container, **sibling** to the **right white
matter**, and it is the **left CNS substrate** of **left
ascending sensory transmission** (left dorsal column, left
spinothalamic, left spinocerebellar), **left descending motor
transmission** (left lateral corticospinal, left anterior
corticospinal, left rubrospinal, left vestibulospinal, left
reticulospinal, left tectospinal), and the **left
propriospinal** local / intersegmental coordination.

**The left white matter is NOT the right white matter — but
the two are MIDLINE-CONTIGUOUS through the anterior and
posterior white commissures.** This is the **most
consequential structural fact** about the left white matter.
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
structure**. The **left white matter is the left half of a
single midline-contiguous tissue**.

**The left white matter is OUTER, the left gray matter is
INNER — the OPPOSITE of the cerebral cortex.** The **left
cerebral cortex** has **gray matter outside** (the left
cortical ribbon) and **white matter inside** (the left
subcortical white matter). The **left spinal cord inverts
this** — **white matter is OUTER** (the left funiculi) and
**gray matter is INNER** (the left horns around the left
half of the central canal). Consumers must **not** import
the **cortical gray-outside / white-inside pattern** into
the left spinal cord.

**The left white matter contains ASCENDING and DESCENDING
tracts — the long-distance highways of the CNS.** The
**left ascending** tracts (**left dorsal column, left
spinothalamic, left spinocerebellar, left spinoreticular,
left spinomesencephalic**) carry **sensory** information
**from the left cord UP to the brain** (or, for some
crossed tracts, **from the right cord** — see *Laterality
Notes*); the **left descending** tracts (**left lateral
corticospinal, left anterior corticospinal, left
rubrospinal, left vestibulospinal, left reticulospinal,
left tectospinal**) carry **motor** commands **from the
brain DOWN to the left cord**. The **left white matter**
is the **left fiber infrastructure** that connects the
left cord to the brain and to itself.

**The left white matter is NOT a single uniform region —
it is REGIONALLY, FUNICULARLY, and TRACT-LEVEL
heterogeneous.** The **left cervical** white matter has
the **largest volume** (the most accumulated ascending /
descending fibers); the **left sacral** white matter has
the **smallest volume** (only the tracts that terminate /
originate at the left sacral cord remain). The **left
dorsal funiculus** (left dorsal column), **left lateral
funiculus** (mixed ascending / descending), and **left
ventral funiculus** (left ventral tracts) are
**functionally distinct regions**. The **individual left
tracts** differ in **direction** (ascending vs.
descending), **crossing** (crossed vs. uncrossed), and
**function** (sensory vs. motor vs. proprioceptive).

**The left white matter is a CNS structure — NOT the
PNS.** The **left spinal nerves**, **left DRGs**, and
**left sympathetic chain** are **PNS** structures that
**interface** with the left cord at the **left dorsal and
ventral rootlets** — the **CNS-PNS transition zone**.
Consumers must **not** conflate the **left white matter**
(CNS) with the **left PNS structures** that **interface**
with it.

**The left white matter is SLEA-FREE.** It is the **left
half of the segmental tract tissue** of the cord — not an
extended-amygdala component, and it carries **no SLEA
warning**.

Funiculus / Tract Composition (prose or prospective
structural children)
-----------------------------------------------------------------
The left white matter is **subdivided** into **three left
funiculi** (dorsal, lateral, ventral) — each containing
**named left tracts**. The funiculi and tracts are
documented as **prose** or as **prospective structural
children** — **verify against the tree**:

*   **Left dorsal funiculus** — the **left dorsal column**
    — the **ascending** fine touch / vibration / conscious
    proprioception pathway. Contains the **left fasciculus
    gracilis** (medial — left lower limb / lower body —
    the **left sacral and lower lumbar** levels' fibers)
    and the **left fasciculus cuneatus** (lateral — left
    upper limb / upper body — the **left T6 and above**
    levels' fibers).

*   **Left lateral funiculus** — a **mixed** ascending /
    descending region:
    - **Left lateral corticospinal tract** — **descending**
      motor (from the **right** motor cortex — the
      **crossed** component).
    - **Left spinothalamic tract** — **ascending** pain /
      temperature (from the **right** dorsal horn — the
      **crossed** component).
    - **Left rubrospinal tract** — **descending** motor
      (from the **right** red nucleus — the **crossed**
      component — flexor bias).
    - **Left dorsal spinocerebellar tract** — **ascending**
      unconscious proprioception (from the **left**
      Clarke's column in the **left** lamina VII — the
      **uncrossed** component).
    - **Left ventral spinocerebellar tract** — **ascending**
      unconscious proprioception (from **left spinal
      border cells** in the **left** ventral horn region
      — the **crossed-then-crossed-back** component).
    - **Left spinoreticular tract** — **ascending**
      arousal / autonomic.
    - **Left spinomesencephalic tract** — **ascending**
      PAG — pain modulation.

*   **Left ventral funiculus** — the left ventral tracts:
    - **Left anterior corticospinal tract** —
      **descending** motor (the **~10% uncrossed**
      component — from the **left** motor cortex — the
      **uncrossed** component).
    - **Left ventral spinothalamic tract** — **ascending**
      pain / temperature (from the **right** dorsal horn
      — the **crossed** component).
    - **Left vestibulospinal tract** — **descending**
      motor (from the **left** vestibular nuclei —
      postural tone).
    - **Left reticulospinal tract** — **descending**
      motor (from the **left** brainstem reticular
      formation — axial tone, locomotion).
    - **Left tectospinal tract** — **descending** motor
      (from the **left** superior colliculus — orienting
      head / neck movements).

*   **Left contribution to the anterior white commissure**
    — the **left-originating** fibers that **cross to the
    right** (the **left** spinothalamic projection neurons
    → **right** spinothalamic tract; the **left** anterior
    corticospinal component → **right** anterior
    corticospinal tract). **A component of the left white
    matter's contribution to the midline**, not a left
    funiculus.

*   **Left contribution to the posterior white commissure**
    — a **small** white-matter crossing **ventral** to the
    dorsal columns. **A component of the left white
    matter's contribution to the midline**, not a left
    funiculus.

**These left funiculi, left tracts, and left commissural
contributions are prose or prospective structural
children.** If the tree wires the **left funiculi** as
structural children, consumers iterate **dorsal_funiculus /
lateral_funiculus / ventral_funiculus** (each funiculus
module then wires its **named left tracts**). If the tree
wires the **left tracts** directly under `left/`, consumers
iterate the **named tracts**. **Verify against the tree.**
The **canonical** subdivision is the **funiculi** — the
**named tracts** are the **funicular** subdivisions.
Consumers that need **tract-level** resolution should
consult the references (Watson et al., 2009; Brodal,
2010), not the tree.

Function in the Human Brain
---------------------------
The left white matter's functions are **left long-distance
axonal transmission** — **left ascending sensory, left
descending motor, and left propriospinal intersegmental**:

*   **Left Ascending Sensory Transmission (Left Cord →
    Brain):** The **left dorsal column** (left dorsal
    funiculus) carries **left fine touch, vibration, and
    conscious proprioception** from the **left primary
    afferents** to the **left medulla** (left nucleus
    gracilis / cuneatus). The **left spinothalamic tract**
    (left lateral and ventral funiculi) carries **right
    pain and temperature** from the **right dorsal horn**
    to the **left thalamus** (VPL) → **left somatosensory
    cortex**. The **left spinocerebellar tracts** (left
    lateral funiculus) carry **left unconscious
    proprioception** to the **left cerebellum**.

*   **Left Descending Motor Transmission (Brain → Left
    Cord):** The **left lateral corticospinal tract** (left
    lateral funiculus) carries **right-sided voluntary
    motor** commands from the **right motor cortex** to the
    **left ventral horn** motor neurons — the **crossed
    component**. The **left anterior corticospinal tract**
    (left ventral funiculus) carries **left-sided
    voluntary motor** commands from the **left motor
    cortex** to the **left medial motor column** — the
    **uncrossed component**. The **left rubrospinal
    tract** (left lateral funiculus) carries **right
    flexor-biased** motor commands from the **right red
    nucleus**. The **left vestibulospinal tract** (left
    ventral funiculus) carries **left postural tone** from
    the **left vestibular nuclei**. The **left
    reticulospinal tract** (left ventral funiculus)
    carries **left axial tone and locomotion** from the
    **left brainstem reticular formation**. The **left
    tectospinal tract** (left ventral funiculus) carries
    **left orienting head / neck** commands from the
    **left superior colliculus**.

*   **Left Propriospinal Intersegmental Coordination:**
    The **left propriospinal fibers** — short intersegmental
    axons in the **left lateral and ventral funiculi** —
    **connect adjacent left segments** and **coordinate
    left multisegmental reflexes and locomotor pattern
    generation** (the **crossing propriospinal fibers**
    coordinate the left and right **CPGs**).

*   **NOT a neuronal cell body region, NOT a synaptic
    integration region, NOT a higher-order processing
    center.** The left white matter is **left axonal
    transmission tissue** — **NOT** the **left gray
    matter** (neurons and synapses), **NOT** the **left
    cortex** (higher-order processing), and **NOT** the
    **left basal ganglia** or **left cerebellum** (motor
    coordination). The **left white matter** is the
    **left fiber infrastructure** — the **left
    long-distance highways** — between the left cord and
    the brain, and between left cord segments.

**The unifying theme:** the left white matter is the
**left half of the outer, tract-bearing** tissue of the
cord — the **left ascending / descending / propriospinal**
fiber infrastructure that connects the left cord to the
brain and to itself. It is **SLEA-free**, **CNS**, and
**NOT the PNS** — and it **inverts the cerebral cortex's
gray-outside / white-inside organization**.

Associated Disorders
--------------------
The left white matter has **strong, named clinical
associations** — **multiple sclerosis**, **ALS**,
**subacute combined degeneration**, and **spinal cord
injury** are the canonical associations:

*   **Multiple Sclerosis (Demyelinating — the canonical
    white-matter disorder):** **Demyelinating plaques** in
    the **left white-matter tracts** — producing **left
    sensory / motor / autonomic** deficits **by tract**
    (left corticospinal, left dorsal column, left
    spinothalamic). **Left cervical cord** is a **common
    site**. **The left white matter is the canonical
    target tissue** of MS.

*   **Amyotrophic Lateral Sclerosis (ALS — the canonical
    motor-tract degeneration):** **Upper and lower motor
    neuron** degeneration — **left corticospinal tract**
    (left lateral column, white matter) and **left ventral
    horn** (alpha motor neurons, gray matter) — producing
    **progressive weakness, atrophy, and spasticity**.
    **The left corticospinal tract (white matter) is the
    left upper motor neuron component** of ALS —
    **"lateral sclerosis"** refers to the **hardening
    (sclerosis) of the lateral corticospinal tracts**
    (left and right) in the white matter.

*   **Subacute Combined Degeneration (Vitamin B12
    deficiency — the canonical combined-tract disorder):**
    **Vitamin B12 deficiency** produces **demyelination**
    of the **left dorsal column** (loss of proprioception /
    vibration → sensory ataxia, Romberg sign) and the
    **left lateral corticospinal tract** (spastic weakness,
    Babinski sign) — the **"combined"** refers to the **two
    white-matter tracts** involved. **The left white matter
    is the canonical target tissue** of B12 deficiency
    (alongside the right).

*   **Tabes Dorsalis (Dorsal Column — the canonical
    dorsal-column disorder):** **Neurosyphilis**-related
    **left dorsal column** degeneration — producing
    **impaired proprioception / vibration**, **sensory
    ataxia**, and the **Romberg sign**. **The left dorsal
    column (white matter) is the primary degeneration
    site** in tabes (the left dorsal root is also
    involved).

*   **Spinal Cord Injury (Traumatic — tract-specific
    deficits by level and pattern):** **Traumatic injury**
    produces **left tract-specific deficits** by **level**
    and **pattern**:
    - **Central cord syndrome** — **left corticospinal**
      and **left spinothalamic** deficits, **greater
      upper than lower limbs** (the left cervical
      corticospinal fibers for the upper limb are
      **more medial** — closer to the left gray matter
      — so they are **more vulnerable** in a central
      cord contusion).
    - **Brown-Séquard syndrome** — **left hemisection**
      produces **ipsilateral (left)** corticospinal and
      dorsal column deficits and **contralateral
      (right)** spinothalamic deficits.
    - **Anterior cord syndrome** — **left corticospinal
      and left spinothalamic** deficits with **left
      dorsal column sparing** (the anterior cord is
      supplied by the **anterior spinal artery**; the
      left dorsal column is supplied by the **left
      posterior spinal artery**).
    - **Posterior cord syndrome** — **left dorsal
      column** deficits with **left corticospinal and
      left spinothalamic sparing** (rare — the posterior
      cord is supplied by the **left posterior spinal
      artery**).
    **The left white-matter tracts** determine the
    **left tract-level deficit pattern** in each
    syndrome.

*   **Leukodystrophies (Hereditary white-matter disorders
    — the canonical genetic white-matter diseases):**
    **Metachromatic leukodystrophy** (arylsulfatase A
    deficiency), **Krabbe disease** (galactocerebrosidase
    deficiency), **adrenoleukodystrophy** (ABCD1
    mutation), and **Pelizaeus-Merzbacher disease**
    (PLP1 mutation) are **hereditary white-matter
    disorders** — **myelin** abnormalities producing
    **progressive motor and cognitive decline**. **The
    left spinal cord white matter** is **involved** in
    several of these (especially
    **adrenoleukodystrophy** and **Krabbe**).

*   **B12 / Copper / Nitrous Oxide Toxicity (Subacute
    Combined Degeneration — nutritional / toxic
    white-matter disorders):** Beyond **B12 deficiency**,
    **copper deficiency** and **chronic nitrous oxide**
    exposure produce **subacute combined degeneration**-
    like syndromes — **left dorsal column and left
    corticospinal tract** involvement. **The left white
    matter** is a **primary target tissue**.

*   **HIV Vacuolar Myelopathy (Vacuolar myelopathy —
    the canonical HIV-related white-matter disorder):**
    **HIV** produces **vacuolar degeneration** of the
    **left lateral and left dorsal white-matter tracts** —
    **spastic weakness, sensory ataxia, and bladder
    dysfunction** — the **left spinal cord white matter**
    is a **primary site**.

*   **NOT the substrate for the following:** The left
    white matter is **not** the substrate for
    **Parkinson's disease** (SNc), **Huntington's
    disease** (striatum), **Alzheimer's disease**
    (hippocampus, nucleus basalis), **Kluver-Bucy
    syndrome** (amygdala), or **progressive supranuclear
    palsy** (SNr / STN). Its clinical relevance is
    **left tract-mediated** — **sensory, motor,
    autonomic, and proprioceptive** — with **multiple
    sclerosis, ALS, and subacute combined degeneration**
    as the **canonical** left-white-matter associations.

Laterality / Midline Notes
--------------------------
This is the **left** white matter module. The left white
matter is **bilaterally symmetric** with the right in its
**basic organization** — and it carries **NO lateralization
warning** — but the **midline-contiguity** and the
**per-tract crossing patterns** are **distinctive** and
**must be documented**:

*   **Midline-Contiguous, Bilaterally Symmetric:** The
    left white matter is **structurally symmetric** with
    the right white matter in its **basic funicular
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
    left white matter's **named tracts** each have their
    **own laterality pattern**:
    - **Left dorsal column** — **UNCROSSED in the cord**
      — carries **left** fine touch / vibration /
      conscious proprioception from the **left primary
      afferents** (left DRG) to the **left medulla**
      (left nucleus gracilis / cuneatus). Crosses in the
      **medulla** (internal arcuate fibers → left medial
      lemniscus → left VPL → left somatosensory cortex).
    - **Left spinothalamic tract** — **CROSSED in the
      cord** (at the anterior white commissure, at the
      segment of entry) — carries **right** pain /
      temperature from the **right dorsal horn** (right
      laminae I and V projection neurons). The **left
      spinothalamic tract originates from the RIGHT
      dorsal horn**.
    - **Left lateral corticospinal tract** — **CROSSED
      at the medulla** — carries **right-sided**
      voluntary motor commands from the **right motor
      cortex** (the right lateral corticospinal tract
      crossed at the medullary decussation into the
      **left** lateral corticospinal tract). The **left
      lateral corticospinal tract originates from the
      RIGHT motor cortex**.
    - **Left anterior corticospinal tract** —
      **UNCROSSED in the cord** — carries **left-sided**
      voluntary motor commands from the **left motor
      cortex** (the **~10%** uncrossed component). The
      **left anterior corticospinal tract originates
      from the LEFT motor cortex**.
    - **Left dorsal spinocerebellar tract** —
      **UNCROSSED in the cord** — carries **left**
      unconscious proprioception from the **left
      Clarke's column** (left lamina VII) to the **left
      cerebellum** (via the **left inferior cerebellar
      peduncle**).
    - **Left ventral spinocerebellar tract** —
      **DOUBLE-CROSSED** — crosses in the **cord**
      (from the **right** spinal border cells →
      **left** ventral spinocerebellar tract) and
      crosses **back** in the **cerebellum** (to the
      **right** cerebellum). The **net laterality** is
      **ipsilateral** to the **original** source
      (right spinal border cells → right cerebellum),
      but the **tract itself** in the left cord
      carries the **right-originating** fibers.
    **The laterality patterns are mixed** — **each
    tract has its own crossing pattern**. Consumers
    must **not** assume a single "left-white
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
    level, where the **left motor cortex** controls the
    **right hand** via the **crossed lateral
    corticospinal tract** — the **white matter itself**
    is **functionally symmetric**. Consumers must **not**
    import a **cortical lateralization warning** into
    the left white matter.

*   **NO SLEA Warning of their own:** The left white
    matter is **SLEA-FREE** — it carries **no SLEA
    warning**. Consumers must **not** import the **SLEA
    warning** into the left white matter.

**A consumer that assumes "left white matter = right
white matter" will be structurally correct** for the
**basic funicular organization** — but they must **not**
treat the two halves as **structurally independent** (the
**commissures** join them), and they must **not** assume
a **single laterality pattern** (**six distinct patterns**
are documented above). The **midline-contiguity** and the
**per-tract crossing patterns** are the **distinctive
laterality facts** of the left white matter — not a
**cortical-style lateralization**.

Design Contract
---------------
*   **No side effects on import.** Pure namespace.
*   **OUTER TISSUE of the LEFT cord half — enclosing the
    left gray matter.** The left white matter is
    **left-outer** (the left funiculi) — the **inverse**
    of the left cerebral cortex's gray-outside /
    white-inside organization.
*   **MIDLINE-CONTIGUOUS with the right white matter —
    NOT a freestanding left half.** The **anterior white
    commissure** and the **posterior white commissure**
    join the two halves at every segment. Consumers must
    **not** treat the left and right white matter as
    **fully independent** — but they must **also not**
    collapse them into **one structure**. The **left
    white matter is the left half of a single
    midline-contiguous tissue**.
*   **No cross-hemisphere imports.** Left side only.
*   **No cross-tissue-type or cross-system imports.**
    This module does **not** import from
    ``.../spinal_cord/white_matter/right/``,
    ``.../spinal_cord/gray_matter/``,
    ``.../spinal_cord/central_canal/`` (if wired),
    ``.../cerebral_hemispheres/left/subcortical/...``
    (the left subcortical white matter),
    ``.../hindbrain/cerebellum/left/`` (if wired),
    ``.../peripheral_nervous_system/``, or any other
    container. The left white matter's relationships
    to the **right white matter** (sibling —
    midline-contiguous), the **left gray matter**
    (sibling tissue type), the **anterior / posterior
    white commissures** (midline joining structures),
    the **central canal** (midline fluid space), the
    **left funiculi** (prospective children), the
    **left tracts** (prose or prospective children of
    the funiculi), the **left spinal nerves / left
    DRGs / left sympathetic chain** (PNS interface),
    the **left meninges** (coverings), and the **left
    cortical / subcortical / cerebellar white-matter
    structures** (internal capsule, corpus callosum,
    arbor vitae) are documented as **prose and
    boundary data**, not as structural parents or
    children.
*   **No hormone imports.** Dependency DAG unchanged:
    ``chemicals_hormones → memory → brainparts``.
*   **Container module — structural children
    (PROSPECTIVE).** The **left funiculi** —
    **dorsal_funiculus**, **lateral_funiculus**,
    **ventral_funiculus** — are the **canonical**
    structural children. **Verify against the tree**
    — if the tree wires the **left named tracts**
    directly under `left/` or the **commissures** at
    the top level, this section needs correction.
*   **WHITE MATTER — NOT the left gray matter.** The
    **left white matter** contains **long-distance
    axons** (the left tracts); the **left gray
    matter** contains **neurons and synapses**.
    Consumers must **not** conflate the two.
*   **WHITE-OUTER / GRAY-INNER — the OPPOSITE of the
    left cerebral cortex.** The **cord inverts** the
    **cortical gray-outside / white-inside**
    organization.
*   **NOT the left cerebral cortex white matter, the
    left basal ganglia white matter, the left
    cerebellar white matter, or the left cerebral
    white-matter tracts.** "**White matter**" is a
    **tissue-type descriptor** — it does **not** make
    these structures the same.
*   **NOT the anterior white commissure or the
    posterior white commissure.** The commissures are
    the **midline** that **joins** the two halves —
    the **left white matter** is the **left
    lateralized** half. If the commissures are wired
    as **separate structures**, the left white matter
    **excludes** them.
*   **NOT the left central canal.** The canal is a
    **midline CSF space** — the **left white matter**
    is the **left lateralized neural tissue**.
*   **NOT the left dorsal horn, left ventral horn,
    left lateral horn, or left half of the gray
    commissure.** Those are **gray-matter**
    structures.
*   **NOT any single left tract.** The **left dorsal
    column**, **left spinothalamic tract**, **left
    lateral corticospinal tract**, and other **left
    tracts** are **components** of the left white
    matter, not the whole.
*   **NOT any single left funiculus.** The **left
    dorsal, left lateral, and left ventral funiculi**
    are **components** of the left white matter, not
    the whole.
*   **NOT the left meninges.** The **left meninges**
    are the **coverings**; the **left white matter**
    is the **enclosed neural tissue**.
*   **NOT the left spinal nerves, left DRGs, or left
    sympathetic chain.** Those are **left PNS**
    structures — the **left white matter** is
    **CNS**.
*   **SEGMENTAL — NOT a single uniform region.** The
    **left cervical, left thoracic, left lumbar, and
    left sacral** white matter are **functionally
    distinct** (cervical > thoracic > lumbar >
    sacral volume gradient) — consumers must **not**
    treat the left white matter as a **uniform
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
    The left white matter is **left segmental tract
    tissue** — **not** an extended-amygdala
    component.
*   **No ``AREA_PATHS`` hop.** The left white matter
    is a **local container** under the white_matter
    container, not a cross-listed leaf.
*   **No nested cross-listing.** The left white
    matter has no nested dual-framing module. It is
    a **container**.
*   **Structural parity with right white matter —
    strict mirror with NO lateralization warning.**
    The left and right white matter modules are
    **structurally identical** in their **funicular
    organization** — same **left / right funiculi**,
    same **left / right tracts**, same **SLEA-free**
    status, same **no lateralization warning**.
    The **midline-contiguity** via the
    **commissures** is **documented in both
    modules** — it is a **shared structural fact**,
    not a **left-only** or **right-only** feature.

Usage
-----
Resolve by path::

    from infrastructure.brainparts.spinal_cord.white_matter import left

Or by fully-qualified path string::

    path = (
        "spinal_cord.white_matter.left"
    )

**Do not** assume the left white matter is the **right
white matter**. The two are **different halves** — but
they are **midline-contiguous** through the **anterior
and posterior white commissures**. Do **not** treat them
as **fully independent** structures, and do **not**
collapse them into **one structure**.

**Do not** assume the left white matter is the **left
gray matter**. The **left gray matter** is the **inner**
tissue (**neuronal cell bodies** — the left horns and
laminae); the **left white matter** is the **outer**
tissue (**myelinated axons** — the left funiculi and
tracts).

**Do not** assume the left white matter is **any single
left tract** — the **left dorsal column**, **left
spinothalamic tract**, **left lateral corticospinal
tract**, and other **left tracts** are **components** of
the left white matter, not the whole.

**Do not** assume the left white matter is **any single
left funiculus** — the **left dorsal**, **left lateral**,
and **left ventral funiculi** are **components** of the
left white matter, not the whole.

**Do not** assume the left white matter is the
**anterior white commissure** or the **posterior white
commissure**. Those are **midline** structures that
**join** the two halves — the **left white matter** is
the **left lateralized** half.

**Do not** assume the left white matter is the **left
cerebral cortex white matter**, the **left basal ganglia
white matter**, the **left cerebellar white matter**, or
the **left cerebral white-matter tracts**.
"**White matter**" is a **tissue-type descriptor** — it
does **not** make these structures the same.

**Do not** assume the left white matter is the **left
dorsal horn**, **left ventral horn**, **left lateral
horn**, or **left half of the gray commissure**. Those
are **gray-matter** structures.

**Do not** assume the left white matter is the **left
meninges**, **central canal**, **CSF**, **left spinal
nerves**, **left DRGs**, or **left sympathetic chain**.
Those are **coverings, fluid spaces, or PNS structures**
— the **left white matter** is the **enclosed CNS
neural tissue**.

**Do not** import the **SLEA warning** into the left
white matter. **The left white matter is SLEA-FREE** —
it is **not** an extended-amygdala component.

**Do not** import a **cortical lateralization warning**
into the left white matter. **The left and right white
matter are functionally symmetric** — there is **no**
verbal / semantic / visuospatial / cortical-style
lateralization in the white matter. The **only
laterality facts** are the **per-tract crossing
patterns** (documented above — six patterns: left
dorsal column uncrossed in the cord; left spinothalamic
crossed in the cord; left lateral corticospinal crossed
at the medulla; left anterior corticospinal uncrossed;
left dorsal spinocerebellar uncrossed; left ventral
spinocerebellar double-crossed).

Iterating the left white matter's (PROSPECTIVE)
structural children (recommended consumer pattern —
verify against the tree)::

    LEFT_WHITE_MATTER_CHILDREN = (
        "dorsal_funiculus",
        "lateral_funiculus",
        "ventral_funiculus",
    )
    # These are the CANONICAL funicular subdivisions of the
    # left white matter. If the tree wires the left NAMED
    # TRACTS directly under left/ (without an intermediate
    # funicular level) or the COMMISSURES at the top level,
    # this tuple needs correction — but the FUNICULI are the
    # canonical functional subdivision, and the consumer must
    # iterate them regardless of the structural wiring.

Reaching the right white matter (recommended consumer
pattern — the SIBLING half)::

    # The right white matter is the RIGHT half of the
    # midline-contiguous outer tissue — joined to the left
    # by the anterior and posterior white commissures:
    #
    #   spinal_cord.white_matter.right
    #
    # The left and right white matter are MIDLINE-CONTIGUOUS
    # (not fully independent) through the commissures.

Reaching the left gray matter (recommended consumer
pattern — the SIBLING tissue type)::

    # The left gray matter is the INNER tissue of the left
    # cord half — neuronal cell bodies in the left horns
    # and laminae:
    #
    #   spinal_cord.gray_matter.left
    #
    # The left white matter is the OUTER tissue; the left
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

Reaching the left spinal nerves (recommended consumer
pattern — the PNS interface)::

    # The left spinal nerves are PNS structures that emerge
    # from the left cord half via the left dorsal and
    # ventral roots — the left dorsal root enters the left
    # dorsal horn (gray matter) and the left dorsal column
    # (white matter), and the left ventral root exits the
    # left ventral horn (gray matter):
    #
    #   peripheral_nervous_system.spinal_nerves.left
    #
    # The left white matter is CNS; the left spinal nerves
    # are PNS. The left dorsal and ventral rootlets are the
    # transition zone.

Reaching the left DRGs (recommended consumer pattern —
the PNS sensory ganglia)::

    # The left DRGs contain the left primary sensory
    # neuron cell bodies whose central axons ENTER the
    # left dorsal horn (gray matter) and the left dorsal
    # column (white matter):
    #
    #   peripheral_nervous_system.dorsal_root_ganglia.left
    #
    # The left DRG is PNS; the left dorsal horn and left
    # dorsal column are CNS.

Reaching the SLEA components (recommended consumer
pattern — NOTE the left white matter is NOT included)::

    # The SLEA continuum includes the central nucleus (in
    # the amygdala) and the BNST, ventral pallidum, and
    # nucleus accumbens (wired elsewhere). It does NOT
    # include the left spinal cord white matter:
    #
    #   ...medial_temporal_lobe.amygdala.central_nucleus
    #   ...extended_amygdala.stria_terminalis.bed_nucleus_of_stria_terminalis
    #   ...basal_ganglia.globus_pallidus.ventral_pallidum
    #   ...basal_ganglia.striatum.ventral_striatum.nucleus_accumbens
    #
    # The left white matter is SLEA-FREE.

Funiculus / tract detail (not wired at this level —
consult references or the funicular modules)::

    # The left white matter's funiculi and tracts are
    # PROSE (or prospective structural children of the
    # left funiculi):
    #   left dorsal funiculus   -> left dorsal column
    #                              (fasciculus gracilis +
    #                              cuneatus)
    #   left lateral funiculus  -> left lateral
    #                              corticospinal,
    #                              spinothalamic,
    #                              rubrospinal, dorsal +
    #                              ventral spinocerebellar,
    #                              spinoreticular,
    #                              spinomesencephalic
    #   left ventral funiculus  -> left anterior
    #                              corticospinal, ventral
    #                              spinothalamic,
    #                              vestibulospinal,
    #                              reticulospinal,
    #                              tectospinal
    #
    # Do not attempt to resolve these as sub-paths of the
    # left white matter unless the tree explicitly wires
    # them.

Left regional-white detail (not wired — consult
references)::

    # The left white matter varies regionally:
    #   left cervical  -> largest white-matter volume
    #   left thoracic  -> intermediate
    #   left lumbar    -> smaller
    #   left sacral    -> smallest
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
*   **SLEA (contrast — the left white matter is not
    included):** Alheid, G.F., Heimer, L. (1988). "New
    perspectives in basal forebrain organization of
    special relevance for neuropsychiatric disorders."
    *Neuroscience* 27:1–39. (SLEA continuum — BNST,
    central nucleus, ventral pallidum, nucleus
    accumbens; NOT the left spinal cord white matter.)
*   NeuroNames — White matter of spinal cord (left);
    FMA — White matter of spinal cord (left member).
"""