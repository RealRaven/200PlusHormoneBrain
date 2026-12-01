"""
infrastructure.brainparts.spinal_cord
======================================

Anatomical Hierarchy
--------------------
::

    brainparts
    ├── forebrain
    ├── midbrain
    ├── hindbrain
    └── spinal_cord   <-- THIS MODULE

**Primary synonym:** Spinal cord; medulla spinalis; the **segmental
CNS axis**; the **caudal CNS division**; the **31-segment
craniocaudal nervous structure** within the vertebral canal.
**Cytoarchitectonic designation:** **Not a Brodmann area.** The
spinal cord gray matter is classified by the **Rexed laminae**
(laminae I–X) — a **cytoarchitectonic** scheme **analogous to** (but
distinct from) the Brodmann areas of the cerebral cortex. The
laminae, the **horns** (dorsal / ventral / lateral), the **white-
matter columns / funiculi** (dorsal / lateral / ventral), and the
**ascending / descending tracts** are documented as **prose**, not
as structural children of this container.
**Part of:** The **brainparts** container — the **spinal cord**
is one of the **four canonical CNS divisions** in this tree
(**forebrain**, **midbrain**, **hindbrain**, **spinal_cord**).
**Structural parent:** ``infrastructure/brainparts/`` → **direct
child** of the brainparts container.
**Structural children (PROSPECTIVE — verify against the tree):**
The **regional segments** — **cervical**, **thoracic**,
**lumbar**, **sacral**, and (if present) **coccygeal**. These are
the **canonical segmental subdivisions** of the cord (8 cervical,
12 thoracic, 5 lumbar, 5 sacral, 1 coccygeal pairs of spinal
nerves). **If the tree wires a different subdivision** — e.g.,
**gray_matter** / **white_matter** at the top level, or
**left** / **right** halves — this section needs correction, and
the **horns**, **columns / funiculi**, and **Rexed laminae** are
documented as **prose** regardless.
**Boundary status (NOT the brainstem / medulla oblongata — the
cord begins BELOW the foramen magnum):** **Boundary case — the
spinal cord is NOT the brainstem.** The **brainstem**
(``.../hindbrain/brainstem/`` or ``.../hindbrain/medulla_oblongata/``
depending on the tree) is the **hindbrain** structure that
**continues** into the spinal cord at the **foramen magnum** —
the anatomical transition is the **spinomedullary junction**
(roughly the **decussation of the pyramids**). The **brainstem**
contains the **medulla oblongata**, **pons**, and **midbrain**
tegmentum structures — the **spinal cord** begins **caudal** to
the medulla. Consumers must **not** conflate the **spinal cord**
with the **medulla oblongata** — the **spinomedullary junction**
is the **structural and functional boundary** between the two
divisions, and the **hindbrain** (not the spinal cord) contains
the medulla.
**Boundary status (NOT the vertebral column — the cord is the
NERVOUS TISSUE, the vertebrae are BONE):** **Boundary case — the
spinal cord is NOT the vertebral column.** The **vertebral
column** is the **bony** structure — **cervical, thoracic,
lumbar, sacral, and coccygeal vertebrae** — that **encloses** the
spinal cord within the **vertebral canal**. The **spinal cord**
is the **nervous tissue** inside. **The segmental levels of the
cord and the vertebral levels of the column do NOT match** — the
cord ends at the **conus medullaris** at the **L1–L2 vertebral
level** in adults, so the **lumbar and sacral cord segments** lie
at the **lower thoracic and upper lumbar vertebral levels**, not
at the lumbar / sacral vertebral levels. This is the **most
consequential consumer trap** for the spinal cord — see
*Boundary status — the SEGMENT-VERTEBRA LEVEL MISMATCH*.
**Boundary status (NOT the spinal nerves — the nerves are PNS, the
cord is CNS):** **Boundary case — the spinal cord is NOT the
spinal nerves.** The **spinal nerves** (31 pairs) are **peripheral
nervous system (PNS)** structures — they **emerge** from the cord
via the **dorsal (sensory) and ventral (motor) roots** and
**exit** the vertebral canal via the **intervertebral foramina**.
The **spinal cord** is **central nervous system (CNS)** —
**dorsal and ventral rootlets** are the **transition zone**. The
**dorsal root ganglion (DRG)** and the **ventral horn motor
neurons** are **CNS / PNS boundary structures** — the **DRG is
PNS**, the **ventral horn is CNS**. Consumers must **not**
conflate the **cord** (CNS) with the **spinal nerves** (PNS) —
**"spinal" does not mean "the same nervous system division."**
**Boundary status (NOT the dorsal root ganglia — the DRGs are PNS
sensory ganglia):** **Boundary case — the spinal cord is NOT the
dorsal root ganglia.** The **dorsal root ganglia (DRG)** are the
**PNS sensory ganglia** on the **dorsal roots** — they contain
the **primary sensory neuron cell bodies** whose **central
axons** enter the **dorsal horn** of the cord. The **DRG is
PNS**; the **cord is CNS**. Consumers must **not** conflate the
**cord** with the **DRG** — the **DRG is the peripheral sensory
input to the cord**, not part of the cord.
**Boundary status (NOT the sympathetic chain / paravertebral
ganglia — those are PNS autonomic ganglia):** **Boundary case —
the spinal cord is NOT the sympathetic chain.** The **sympathetic
chain** (paravertebral ganglia) is the **PNS autonomic ganglion
chain** — it lies **bilateral to the vertebral column** and is
**outside** the cord. The **intermediolateral cell column**
(IML; **lateral horn** of the **T1–L2** cord segments) is the
**CNS preganglionic sympathetic** population — it **projects to**
the sympathetic chain, but the **chain itself is PNS**.
Consumers must **not** conflate the **cord** (CNS) with the
**sympathetic chain** (PNS) — the **lateral horn** is the **CNS
source**; the **chain** is the **PNS relay**.
**Boundary status (NOT the meninges — the coverings are separate
structures):** **Boundary case — the spinal cord is NOT the
meninges.** The **meninges** — **dura mater**, **arachnoid
mater**, **pia mater** — are the **connective-tissue coverings**
of the cord. The **denticulate ligaments** (pia-derived) and the
**filum terminale** (pia-derived) are **meningeal** structures.
The **spinal cord** is the **nervous tissue** **enclosed** by
the meninges. Consumers must **not** conflate the **cord** with
the **meninges** — the **meninges** are the **coverings**; the
**cord** is the **neural tissue**.
**Boundary status (NOT the cauda equina — the cauda equina is
BELOW the conus medullaris):** **Boundary case — the spinal cord
is NOT the cauda equina.** The **cauda equina** ("horse's tail")
is the **bundle of lumbar and sacral spinal nerve roots** that
**descends below the conus medullaris** (the **L1–L2 vertebral
level** in adults) within the **lumbar cistern** — it is
**composed of PNS nerve roots**, not cord tissue. The **cord
ends** at the **conus medullaris**; the **cauda equina** is the
**PNS continuation**. Consumers must **not** conflate the **cord**
with the **cauda equina** — the **cord is the CNS structure**;
the **cauda equina is the PNS nerve-root bundle** below it.
**Boundary status (NOT the central canal — the central canal is
the CSF space WITHIN the cord):** **Boundary case — the spinal
cord is NOT the central canal.** The **central canal** is the
**CSF-filled ependymal-lined space** at the **center of the
cord's gray matter** — the **caudal continuation of the
ventricular system** (the **fourth ventricle** → **central canal**
→ **terminal ventricle**). The **cord** is the **neural tissue**
**surrounding** the central canal. Consumers must **not** conflate
the **cord** with the **central canal** — the **canal** is a
**fluid space within** the cord; the **cord** is the
**surrounding neural tissue**.
**Boundary status (NOT the cerebrospinal fluid — the CSF is a
separate compartment):** **Boundary case — the spinal cord is
NOT the cerebrospinal fluid.** The **CSF** is the **fluid** in
the **subarachnoid space** (surrounding the cord) and the
**central canal** (within the cord). The **cord** is the **neural
tissue** **bathed by** the CSF. Consumers must **not** conflate
the **cord** with the **CSF** — the **CSF** is the
**extracellular fluid compartment**; the **cord** is the
**cellular neural tissue**.
**Boundary status (NOT a single uniform structure — SEGMENTAL
organization with FUNCTIONALLY DISTINCT regions):** **Boundary
case — the spinal cord is NOT a single uniform structure.** It
is a **segmental** structure with **31 pairs of spinal nerves**
(**8 cervical, 12 thoracic, 5 lumbar, 5 sacral, 1 coccygeal**)
— and the **segments** are **functionally distinct**:
*   **Cervical** (C1–C8) — **upper limb** motor / sensory
    (via the **cervical enlargement**, C5–T1) and **descending
    corticospinal** traffic.
*   **Thoracic** (T1–T12) — **trunk** motor / sensory and the
    **intermediolateral cell column** (T1–L2, **sympathetic**
    preganglionic).
*   **Lumbar** (L1–L5) — **lower limb** motor / sensory (via
    the **lumbar enlargement**, L1–S3).
*   **Sacral** (S1–S5) — **pelvic** motor / sensory, **sacral
    parasympathetic** preganglionic (S2–S4), and **Onuf's
    nucleus** (S2–S4, **sphincter** motor).
*   **Coccygeal** (Co1) — **vestigial** segment.
**Each region is functionally distinct** — the tree may wire them
as **structural children**, or as **prose**. Consumers must
**not** treat the spinal cord as a **single uniform structure** —
it is a **segmental, regionally specialized** CNS division.
**Boundary status (NOT the GRAY MATTER / WHITE MATTER as separate
structures — they are TISSUE TYPES within the cord):** **Boundary
case — the spinal cord is NOT "gray matter" or "white matter"
as separate structures.** The **gray matter** (neuronal cell
bodies; **horns** and **Rexed laminae**) and the **white matter**
(myelinated axons; **columns / funiculi** and **tracts**) are
**tissue types** *within* the cord — not **separate structures**.
**The cord's gray matter is INNER and the white matter is OUTER**
— **the OPPOSITE of the cerebral cortex**, where gray matter is
outer and white matter is inner. This is the **organizational
inversion** that consumers must remember — the **spinal cord
gray matter is central** (around the central canal), the **white
matter is peripheral** (in the funiculi). Consumers must **not**
conflate the **cord** with its **gray matter** or **white
matter** — they are **tissue components**, not separate
structures.
**Boundary status (NOT any single white-matter tract — the tracts
are PROSE, not structural children):** **Boundary case — the
spinal cord is NOT the corticospinal tract, the spinothalamic
tract, the dorsal column-medial lemniscus pathway, or any other
single white-matter pathway.** The **corticospinal tract** (in
the **lateral** and **anterior** funiculi) is the **descending
motor** pathway; the **spinothalamic tract** (in the **lateral**
funiculus) is the **ascending pain / temperature** pathway; the
**dorsal columns** (in the **dorsal funiculus**) are the
**ascending proprioception / vibration** pathway. These are
**fiber tracts WITHIN the cord** — not the cord itself. The
**tracts** are documented as **prose**, not as structural
children. Consumers must **not** conflate the **cord** with any
single **tract** — the **tracts are components**; the **cord is
the container**.
**Boundary status (NOT the forebrain, midbrain, or hindbrain —
the cord is a SIBLING, not a child):** **Boundary case — the
spinal cord is a SIBLING of the forebrain, midbrain, and
hindbrain, not a child of any of them.** The **brainparts**
container holds the **four canonical divisions** — **forebrain**,
**midbrain**, **hindbrain**, **spinal_cord**. The **spinal cord**
is **not** part of the **forebrain**, **midbrain**, or
**hindbrain** — it is the **caudal division** of the CNS,
**continuous** with the **hindbrain** (medulla) at the
**spinomedullary junction** but **structurally distinct**.
Consumers must **not** resolve the spinal cord through the
forebrain / midbrain / hindbrain paths — it is a **direct child
of brainparts**.
**Boundary status (NOT a SLEA component — the spinal cord is
outside the extended amygdala):** **Boundary case — the spinal
cord is SLEA-FREE.** The **SLEA continuum** includes the
**central nucleus** (amygdala), the **BNST**, the **ventral
pallidum**, and the **nucleus accumbens** — all **forebrain**
structures. The **spinal cord** is a **caudal CNS division** —
it is **not** an extended-amygdala component, and it carries
**no SLEA warning**. Consumers must **not** import the SLEA
warning into the spinal cord.

Overview
--------
The spinal cord is the **segmental caudal division** of the
**central nervous system** — the **31-segment** structure within
the **vertebral canal**, **continuous** with the **medulla
oblongata** at the **foramen magnum** and **ending** at the
**conus medullaris** (**L1–L2 vertebral level** in adults). It is
a **top-level container** under **brainparts** (sibling to
**forebrain**, **midbrain**, **hindbrain**), and it is the
**canonical CNS substrate** for **sensory transmission, motor
output, segmental reflexes, autonomic outflow, and locomotor
pattern generation**.

**The spinal cord is a CNS structure — NOT the PNS.** The **spinal
nerves**, the **dorsal root ganglia**, and the **sympathetic
chain** are **PNS** structures that **interface** with the cord.
The **dorsal and ventral rootlets** are the **transition zone**.
This is the **most consequential boundary** for the spinal cord
— consumers must **not** conflate the **cord** (CNS) with the
**spinal nerves** (PNS).

**The spinal cord's gray matter is INNER, white matter is OUTER —
the OPPOSITE of the cerebral cortex.** The **gray matter**
(neuronal cell bodies; **horns** and **Rexed laminae**) surrounds
the **central canal** at the **center** of the cord; the **white
matter** (myelinated axons; **funiculi** and **tracts**)
surrounds the gray matter on the **outside**. This is the
**organizational inversion** relative to the cerebral cortex —
consumers must **not** assume the cortical gray-outside /
white-inside pattern applies to the cord.

**The spinal cord's SEGMENTAL LEVELS do NOT match the VERTEBRAL
levels.** The **conus medullaris** (cord terminus) is at the
**L1–L2 vertebral level** in adults — so the **lumbar and sacral
cord segments** lie at the **lower thoracic and upper lumbar
vertebral levels**, and the **cauda equina** (lumbar and sacral
nerve roots) descends **below** the conus to exit at their
**corresponding intervertebral foramina**. This is the **most
consequential segment-vertebra level trap** — consumers must
**not** assume "lumbar cord segment" means "at the lumbar
vertebral level."

**The spinal cord is SEGMENTALLY ORGANIZED with FUNCTIONALLY
DISTINCT regions.** The **cervical**, **thoracic**, **lumbar**,
**sacral**, and **coccygeal** segments have **different** motor
/ sensory / autonomic functions — the **cervical** and **lumbar
enlargements** serve the **upper and lower limbs**; the
**thoracic** **intermediolateral cell column** is the
**sympathetic** preganglionic source; the **sacral**
**parasympathetic** nucleus and **Onuf's nucleus** serve
**pelvic** and **sphincter** functions. Consumers must **not**
treat the cord as a **single uniform structure**.

**The spinal cord is a MIDLINE structure with BILATERAL
SYMMETRY — but it is NOT functionally lateralized in the way the
cerebral hemispheres are.** The **left and right halves** are
**joined** by **commissural fibers** (anterior white commissure,
gray commissure) and **functionally integrated** at every
segment. The tree may wire **regional segments** as **structural
children** (the canonical subdivision) or **left/right halves**
(less standard) — see *Laterality / Midline Notes*.

**The spinal cord is SLEA-FREE.** It is a **caudal CNS division**
— not an extended-amygdala component, and it carries **no SLEA
warning**.

Regional Composition (prospective structural children — verify
against the tree)
-------------------------------------------------------------------
The spinal cord is **segmentally organized** into **regional
subdivisions** — the **canonical segmental structure** (31 pairs
of spinal nerves: **8 cervical, 12 thoracic, 5 lumbar, 5 sacral,
1 coccygeal**):

*   **Cervical** (C1–C8) — the **upper limb** motor / sensory
    region (via the **cervical enlargement**, C5–T1) and the
    **descending corticospinal** traffic from the cortex. The
    **cervical cord** has the **largest white-matter volume**
    (the **most ascending / descending fibers**).

*   **Thoracic** (T1–T12) — the **trunk** motor / sensory region
    and the **intermediolateral cell column** (T1–L2,
    **sympathetic** preganglionic). The **thoracic cord** has
    the **smallest gray-matter volume** (no limb enlargement).

*   **Lumbar** (L1–L5) — the **lower limb** motor / sensory
    region (via the **lumbar enlargement**, L1–S3). The **lumbar
    cord** has the **largest gray-matter volume** (the **lower-
    limb motor / sensory neuron pools**).

*   **Sacral** (S1–S5) — the **pelvic** motor / sensory region,
    **sacral parasympathetic** preganglionic (S2–S4), and
    **Onuf's nucleus** (S2–S4, **sphincter** motor).

*   **Coccygeal** (Co1) — the **vestigial** segment.

**These regions are the PROSPECTIVE structural children** of the
spinal_cord container — **verify against the tree**. If the tree
wires **gray_matter** / **white_matter** at the top level, or
**left** / **right** halves, the structural children section
needs correction — the **regional** subdivision is the
**canonical** one, but the tree may have chosen a different
organization.

Horn / Column / Lamina Composition (prose, not structural
children)
-----------------------------------------------------------------
The spinal cord gray and white matter are **subdivided** into
**horns**, **columns**, and **Rexed laminae** — documented as
**prose**, not as structural children:

*   **Dorsal horn** (posterior horn) — the **sensory** gray
    matter. **Rexed laminae I–VI.** Receives **primary afferent**
    input from the **dorsal root** (Aβ, Aδ, C fibers).

*   **Ventral horn** (anterior horn) — the **motor** gray
    matter. **Rexed laminae VIII–IX** (and the **medial motor
    column** and **lateral motor column**). Contains the
    **alpha motor neurons** (skeletal muscle) and **gamma motor
    neurons** (muscle spindle intrafusal fibers).

*   **Lateral horn** (intermediolateral cell column) —
    **T1–L2** only. **Rexed lamina VII.** The **preganglionic
    sympathetic** neurons. The **sacral parasympathetic**
    preganglionic neurons (S2–S4) are **not** in a "lateral
    horn" — they are in the **intermediate gray** (also
    lamina VII).

*   **Rexed laminae I–X** — the **cytoarchitectonic**
    classification of the gray matter (Rexed, 1952, 1954):
    - **I–VI** — **dorsal horn** (sensory).
    - **VII** — **intermediate gray** (including the **IML**,
      **Clarke's column** / nucleus dorsalis, and the **sacral
      parasympathetic** nucleus).
    - **VIII–IX** — **ventral horn** (motor).
    - **X** — **gray commissure** (around the central canal).

*   **Dorsal column / funiculus** — the **ascending
    proprioception / vibration / fine touch** pathway
    (**fasciculus gracilis** and **fasciculus cuneatus**). The
    **dorsal column-medial lemniscus (DCML)** system.

*   **Lateral column / funiculus** — the **corticospinal tract**
    (descending motor), the **spinothalamic tract** (ascending
    pain / temperature), the **rubrospinal tract**,
    **spinocerebellar tracts**, and **propriospinal** fibers.

*   **Ventral column / funiculus** — the **anterior
    corticospinal tract**, the **spinothalamic** (anterior)
    tract, and **vestibulospinal / reticulospinal** fibers.

*   **Anterior white commissure** — the **crossing** fibers
    (spinothalamic, anterior corticospinal) — the **structural
    basis** of the **contralateral** sensory / motor
    organization.

*   **Central canal** — the **CSF-filled ependymal-lined
    space** at the center of the gray matter — the **caudal
    continuation of the ventricular system** (fourth ventricle
    → central canal → terminal ventricle).

**These horns, columns, and laminae are prose, not structural
children.** The tree wires the **spinal_cord** as a **container**
whose structural children are the **regional segments** (if
wired). Consumers that need **lamina-level** or **tract-level**
resolution should consult the references (Rexed, 1952, 1954;
Watson et al., 2009), not the tree.

Function in the Human Brain
---------------------------
The spinal cord's functions are **segmental CNS processing** —
**sensory transmission, motor output, reflexes, autonomic
outflow, and locomotor pattern generation**:

*   **Ascending Sensory Transmission (Cord → Brain):** The
    **dorsal horn** receives **primary afferent** input and
    relays it via **ascending tracts** — the **dorsal column-
    medial lemniscus** (proprioception, vibration, fine touch),
    the **spinothalamic tract** (pain, temperature, crude
    touch), and the **spinocerebellar tracts** (unconscious
    proprioception). These are the **sensory highways** from
    the body to the brain.

*   **Descending Motor Transmission (Brain → Cord):** The
    **ventral horn** receives **descending** input via the
    **corticospinal tract** (voluntary movement), the
    **rubrospinal tract** (flexor bias), the **vestibulospinal
    tract** (postural tone), and the **reticulospinal tract**
    (axial tone, locomotion). These are the **motor highways**
    from the brain to the body.

*   **Segmental Reflexes:** The **monosynaptic stretch reflex**
    (muscle spindle → Ia afferent → alpha motor neuron) and
    the **polysynaptic flexion withdrawal reflex** (nociceptor
    → dorsal horn interneuron → ventral horn motor neuron) are
    **segmental** — they are **integrated at the cord level**
    and **modulated** by descending input.

*   **Autonomic Outflow:** The **thoracolumbar sympathetic**
    preganglionic neurons (**T1–L2 IML**) and the **sacral
    parasympathetic** preganglionic neurons (**S2–S4
    intermediate gray**) are the **CNS sources** of the
    autonomic nervous system. The **Onuf's nucleus** (S2–S4)
    is the **sphincter motor** nucleus.

*   **Locomotor Pattern Generation:** The **spinal central
    pattern generators (CPGs)** — networks of **propriospinal**
    interneurons in the **ventral horn** — produce the
    **rhythmic alternating flexion / extension** of
    **stepping** in the absence of descending input (documented
    in **spinal-cord-injured** patients and **animal** models;
    Dietz, 2010). The **CPGs** are the **spinal substrate** of
    **locomotion** — the **brain** provides **initiation,
    speed, and direction**, but the **cord** provides the
    **rhythm**.

*   **NOT a brain structure, NOT a peripheral structure, NOT a
    uniform relay.** The spinal cord is a **segmental CNS
    division** — it is **NOT** the **brain** (forebrain,
    midbrain, hindbrain), **NOT** the **PNS** (nerves, ganglia),
    and **NOT** a **uniform relay** (each segment has **local**
    processing, **reflex** integration, and **pattern
    generation**).

**The unifying theme:** the spinal cord is the **segmental caudal
CNS axis** — the **sensory / motor / autonomic / locomotor**
substrate — organized into **regional segments** (**cervical,
thoracic, lumbar, sacral, coccygeal**), with **inner gray
matter** (horns, Rexed laminae) and **outer white matter**
(funiculi, tracts). It is **SLEA-free**, **CNS**, and **NOT the
PNS** — the **spinal nerves, DRGs, and sympathetic chain** are
**PNS structures** that **interface** with it.

Associated Disorders
--------------------
The spinal cord has **strong, named clinical associations** —
**spinal cord injury** is the **canonical** association, with
**demyelinating, degenerative, and developmental** disorders
documented **by region**:

*   **Spinal Cord Injury (SCI — the canonical association):**
    **Traumatic** injury (fracture, dislocation, penetrating
    trauma) produces **segmental** deficits — **tetraplegia**
    (cervical), **paraplegia** (thoracic / lumbar), and
    **autonomic** dysfunction (neurogenic bladder, orthostatic
    hypotension, thermoregulatory failure). The **level of
    injury** determines the **deficit** — **C1–C4** = ventilator
    dependence, **C5–C8** = upper-limb deficits, **T1–T12** =
    trunk / lower-limb deficits, **L1–S5** = lower-limb /
    pelvic deficits. **Central cord syndrome** (cervical cord
    injury with **greater upper-limb than lower-limb** weakness
    — the **lateral corticospinal fibers** for the upper limb
    are **more medial** in the cervical cord) is the **canonical
    cord-syndrome pattern**.

*   **Brown-Séquard Syndrome (Hemisection):** **Hemisection**
    of the cord produces **ipsilateral** motor weakness (cortico-
    spinal), **ipsilateral** proprioception / vibration loss
    (dorsal column), and **contralateral** pain / temperature
    loss (spinothalamic) — the **canonical cord-syndrome
    pattern** that demonstrates the **crossing** of the
    spinothalamic tract and the **non-crossing** of the dorsal
    column and corticospinal tract.

*   **Syringomyelia (Central Cord Syndrome):** A **fluid-filled
    cavity (syrinx)** in the **central gray matter** — typically
    **cervical** — produces **cape-like** (suspended) **pain /
    temperature** loss (the **crossing** spinothalamic fibers
    are the **first** to be involved), with **preserved**
    dorsal column function. **Associated with Chiari I
    malformation**.

*   **Amyotrophic Lateral Sclerosis (ALS — the canonical
    motor-neuron degeneration):** **Upper and lower motor neuron**
    degeneration — **corticospinal tract** (lateral column) and
    **ventral horn** (alpha motor neurons) — producing
    **progressive weakness, atrophy, and spasticity**. **Onuf's
    nucleus** (S2–S4) and the **ocular motor nuclei** are
    **relatively spared** (the **canonical ALS dissociation**).

*   **Multiple Sclerosis (Demyelinating — the canonical
    demyelinating disorder):** **Demyelinating plaques** in the
    **white-matter tracts** — producing **sensory / motor /
    autonomic** deficits **by tract** (corticospinal, dorsal
    column, spinothalamic). **Cervical cord** is the **most
    common** site.

*   **Tabes Dorsalis (Dorsal Column — the canonical dorsal-column
    disorder):** **Neurosyphilis**-related **dorsal column**
    degeneration — producing **impaired proprioception /
    vibration**, **sensory ataxia**, and the **Romberg sign**.

*   **Spinal Muscular Atrophy (SMA — the canonical lower motor
    neuron disorder):** **Ventral horn alpha motor neuron**
    degeneration — producing **progressive weakness and
    atrophy** with **preserved sensation** and **preserved
    upper motor neurons**.

*   **Poliomyelitis (Anterior Horn — the canonical viral
    motor-neuron disorder):** **Poliovirus** destroys **ventral
    horn alpha motor neurons** — producing **asymmetric
    flaccid paralysis** with **preserved sensation** and
    **preserved upper motor neurons**.

*   **Friedreich Ataxia (Dorsal Column / Spinocerebellar —
    the canonical hereditary ataxia):** **Dorsal column,
    spinocerebellar, and corticospinal** degeneration —
    producing **ataxia, proprioceptive loss, and
    corticospinal signs**.

*   **Spina Bifida / Myelomeningocele (Developmental — the
    canonical neural-tube defect):** **Failure of neural-tube
    closure** — producing **cord malformation** and
    **segmental** deficits.

*   **Conus Medullaris Syndrome vs. Cauda Equina Syndrome
    (the canonical "conus vs. cauda" distinction):** **Conus
    medullaris** lesions (L1–L2) produce **symmetric** motor /
    sensory / autonomic deficits; **cauda equina** lesions
    (below L1–L2) produce **asymmetric** radicular motor /
    sensory deficits and **sacral** autonomic dysfunction.
    The **two syndromes** are **distinguished by symmetry,
    motor-neuron pattern, and radicular pain** — the
    **canonical** "conus vs. cauda" diagnostic distinction.

*   **NOT the substrate for the following:** The spinal cord is
    **not** the substrate for **Parkinson's disease** (SNc),
    **Huntington's disease** (striatum), **Alzheimer's disease**
    (hippocampus, nucleus basalis), **Kluver-Bucy syndrome**
    (amygdala), **progressive supranuclear palsy** (SNr / STN),
    or **hemiballismus** (STN). Its clinical relevance is
    **segmental** — **sensory / motor / autonomic / reflex /
    locomotor** — with **spinal cord injury** as the **canonical**
    association.

Laterality / Midline Notes
--------------------------
The spinal cord is a **MIDLINE structure with BILATERAL
SYMMETRY** — and it carries **NO warning**:

*   **Midline, Bilaterally Symmetric:** The spinal cord is a
    **single midline structure** with **left and right halves**
    that are **joined** by the **anterior white commissure**
    and the **gray commissure** at every segment. The **left
    and right halves** are **functionally integrated** —
    **not functionally lateralized** in the way the **cerebral
    hemispheres** are.

*   **Structural Wiring (Verify Against Tree):** The tree may
    wire the spinal cord as a **container** with **regional
    segments** (**cervical, thoracic, lumbar, sacral,
    coccygeal**) as **structural children** — the
    **canonical** subdivision — or it may wire **left / right
    halves** at the top level (less standard, but possible
    given the tree's hemisphere convention). If the tree uses
    **left / right halves**, the **regional segments** are
    still the **functional** subdivision — the **consumer
    must iterate both**.

*   **No Lateralization Warning of their own:** The spinal cord
    is **NOT** a **lateralized** structure in the way the
    cerebral hemispheres are. The **left and right halves**
    are **functionally symmetric** — the **descending
    corticospinal** fibers **cross** at the **medullary
    decussation** (so the **left cortex** controls the **right
    body**), but the **cord itself** is **functionally
    bilateral**. Consumers must **not** import a
    **lateralization warning** into the spinal cord — there is
    **no** left/right functional asymmetry in the cord that
    would warrant one.

*   **NO SLEA Warning of their own:** The spinal cord is a
    **caudal CNS division** — it is **not** an extended-amygdala
    component, and it carries **no SLEA warning**. Consumers
    must **not** import the **SLEA warning** into the spinal
    cord.

**A consumer that assumes "the spinal cord is a paired
structure" will be partially right** — it has **left and right
halves** at every segment, but they are **functionally
integrated** and **not functionally lateralized** in the way
the cerebral hemispheres are. The **functional** subdivision is
**regional** (cervical / thoracic / lumbar / sacral /
coccygeal), not **sided**.

Design Contract
---------------
*   **No side effects on import.** Pure namespace.
*   **TOP-LEVEL CNS CONTAINER — sibling of forebrain, midbrain,
    hindbrain.** The spinal cord is a **direct child of
    brainparts** — not a child of any of the other three CNS
    divisions.
*   **No cross-system imports.** This module does **not** import
    from ``.../forebrain/``, ``.../midbrain/``, ``.../hindbrain/``,
    or any other container. The spinal cord's relationships to
    the **brainstem** (hindbrain), the **spinal nerves** (PNS),
    the **DRGs** (PNS), the **sympathetic chain** (PNS), the
    **meninges**, the **cauda equina**, the **central canal**,
    and the **vertebral column** are documented as **prose and
    boundary data**, not as structural parents or children.
*   **No hormone imports.** Dependency DAG unchanged:
    ``chemicals_hormones → memory → brainparts``.
*   **Container module — structural children (PROSPECTIVE).**
    The **regional segments** — **cervical**, **thoracic**,
    **lumbar**, **sacral**, and (if present) **coccygeal** —
    are the **canonical** structural children. **Verify
    against the tree** — if the tree wires **gray_matter** /
    **white_matter** or **left** / **right** halves at the
    top level, this section needs correction. The **horns**,
    **columns / funiculi**, **Rexed laminae**, and **tracts**
    are documented as **prose**, not as structural children.
*   **CNS — NOT the PNS.** The spinal cord is **central
    nervous system** — the **spinal nerves**, **DRGs**, and
    **sympathetic chain** are **peripheral nervous system**
    structures that **interface** with it. Consumers must
    **not** conflate the **cord** (CNS) with the **spinal
    nerves** (PNS).
*   **SEGMENTAL — NOT a single uniform structure.** The
    **cervical, thoracic, lumbar, sacral, and coccygeal**
    segments are **functionally distinct** — consumers must
    **not** treat the cord as a **uniform relay**.
*   **GRAY MATTER INNER, WHITE MATTER OUTER — the OPPOSITE of
    the cerebral cortex.** The **cord's gray matter is central**
    (around the central canal); the **white matter is
    peripheral** (funiculi). Consumers must **not** assume the
    **cortical gray-outside / white-inside pattern** applies
    to the cord.
*   **SEGMENT-VERTEBRA LEVEL MISMATCH — the canonical consumer
    trap.** The **conus medullaris** (cord terminus) is at the
    **L1–L2 vertebral level** — the **lumbar and sacral cord
    segments** are at the **lower thoracic and upper lumbar
    vertebral levels**, and the **cauda equina** descends
    **below** the conus. Consumers must **not** assume "lumbar
    cord segment" means "at the lumbar vertebral level."
*   **NOT the brainstem / medulla oblongata.** The **medulla**
    is a **hindbrain** structure — the cord begins **caudal**
    to it at the **spinomedullary junction**.
*   **NOT the vertebral column.** The **vertebrae** are bone;
    the **cord** is nervous tissue.
*   **NOT the meninges.** The **dura, arachnoid, and pia** are
    **coverings** — the **cord** is the **enclosed neural
    tissue**.
*   **NOT the cauda equina.** The **cauda equina** is the
    **PNS nerve-root bundle** below the **conus medullaris** —
    **not** cord tissue.
*   **NOT the central canal or the CSF.** The **central canal**
    is the **CSF space within** the cord; the **cord** is the
    **surrounding neural tissue**.
*   **NOT any single white-matter tract.** The
    **corticospinal**, **spinothalamic**, **dorsal column**,
    and other **tracts** are **components**, not the **cord
    itself**.
*   **SLEA-FREE — no extended-amygdala relationship.** The
    spinal cord is a **caudal CNS division** — **not** an
    extended-amygdala component.
*   **No ``AREA_PATHS`` hop.** The spinal cord is a **top-level
    container** — not a cross-listed leaf.
*   **No nested cross-listing.** The spinal cord has no nested
    dual-framing module. It is a **top-level container**.
*   **Structural wiring — verify against tree.** If the tree
    uses **regional segments** as children, consumers iterate
    **cervical → thoracic → lumbar → sacral → coccygeal**. If
    the tree uses **left / right halves**, consumers iterate
    **left → right** (and the **regional segments** are still
    the **functional** subdivision — both halves must be
    iterated).

Usage
-----
Resolve by path::

    from infrastructure.brainparts import spinal_cord

Or by fully-qualified path string::

    path = (
        "spinal_cord"
    )

**Do not** assume the spinal cord is the **brainstem** or the
**medulla oblongata**. The **medulla** is a **hindbrain**
structure — the cord begins **caudal** to it at the
**spinomedullary junction**.

**Do not** assume the spinal cord is the **vertebral column**.
The **vertebrae** are bone; the **cord** is nervous tissue.
**The cord ends at L1–L2 (conus medullaris) — the lumbar and
sacral cord segments lie at the lower thoracic and upper lumbar
vertebral levels, NOT at the lumbar / sacral vertebral levels.**

**Do not** assume the spinal cord is the **spinal nerves**, the
**dorsal root ganglia**, or the **sympathetic chain**. Those are
**PNS** structures — the **cord** is **CNS**. The **dorsal and
ventral rootlets** are the **transition zone**.

**Do not** assume the spinal cord is the **meninges**, the
**cauda equina**, the **central canal**, or the **CSF**. Those
are **coverings, nerve-root bundles, fluid spaces, or fluid
compartments** — the **cord** is the **enclosed neural
tissue**.

**Do not** assume the spinal cord is the **corticospinal
tract**, the **spinothalamic tract**, the **dorsal column**, or
any other single **white-matter pathway**. Those are
**components** — the **cord** is the **container**.

**Do not** assume the spinal cord is a **single uniform
structure**. It is **segmentally organized** — **cervical,
thoracic, lumbar, sacral, coccygeal** — with **functionally
distinct** regions.

**Do not** import the **SLEA warning** into the spinal cord.
**The spinal cord is SLEA-FREE** — it is **not** an
extended-amygdala component.

**Do not** assume the spinal cord is a **left/right lateralized
structure**. It has **left and right halves** at every segment,
but they are **functionally integrated** — **not functionally
lateralized** in the way the **cerebral hemispheres** are. The
**functional** subdivision is **regional** (cervical /
thoracic / lumbar / sacral / coccygeal), **not sided**.

Iterating the spinal cord's (PROSPECTIVE) structural children
(recommended consumer pattern — verify against the tree)::

    SPINAL_CORD_CHILDREN = (
        "cervical",
        "thoracic",
        "lumbar",
        "sacral",
        # "coccygeal",  # if present
    )
    # These are the CANONICAL regional segments. If the tree
    # wires gray_matter / white_matter or left / right halves
    # at the top level, this tuple needs correction — but the
    # REGIONAL subdivision is still the functional one, and
    # the consumer must iterate it regardless of the structural
    # wiring.

Reaching the brainstem (recommended consumer pattern — the
hindbrain neighbor at the spinomedullary junction)::

    # The brainstem (medulla oblongata, pons, midbrain) is a
    # HINDBRAIN structure — the spinal cord begins CAUDAL to the
    # medulla at the spinomedullary junction:
    #
    #   hindbrain.brainstem
    #
    # The spinal cord is a SIBLING of the hindbrain — NOT a child
    # of it.

Reaching the spinal nerves (recommended consumer pattern — the
PNS interface)::

    # The spinal nerves (31 pairs) are PNS structures that
    # emerge from the cord via the dorsal and ventral roots and
    # exit the vertebral canal via the intervertebral foramina:
    #
    #   peripheral_nervous_system.spinal_nerves
    #
    # The cord is CNS; the nerves are PNS. The dorsal and ventral
    # rootlets are the transition zone.

Reaching the dorsal root ganglia (recommended consumer pattern —
the PNS sensory ganglia)::

    # The dorsal root ganglia (DRGs) are PNS sensory ganglia on
    # the dorsal roots — they contain the primary sensory neuron
    # cell bodies whose central axons enter the dorsal horn:
    #
    #   peripheral_nervous_system.dorsal_root_ganglia
    #
    # The DRG is PNS; the cord is CNS.

Reaching the sympathetic chain (recommended consumer pattern —
the PNS autonomic ganglia)::

    # The sympathetic chain (paravertebral ganglia) is a PNS
    # autonomic ganglion chain that lies bilateral to the
    # vertebral column — the intermediolateral cell column
    # (T1-L2) of the CORD projects TO it, but the chain itself
    # is PNS:
    #
    #   peripheral_nervous_system.autonomic.sympathetic_chain
    #
    # The cord's lateral horn is the CNS source; the chain is
    # the PNS relay.

Reaching the SLEA components (recommended consumer pattern — NOTE
the spinal cord is NOT included)::

    # The SLEA continuum includes the central nucleus (in the
    # amygdala) and the BNST, ventral pallidum, and nucleus
    # accumbens (wired elsewhere). It does NOT include the
    # spinal cord:
    #
    #   ...medial_temporal_lobe.amygdala.central_nucleus
    #   ...extended_amygdala.stria_terminalis.bed_nucleus_of_stria_terminalis
    #   ...basal_ganglia.globus_pallidus.ventral_pallidum
    #   ...basal_ganglia.striatum.ventral_striatum.nucleus_accumbens
    #
    # The spinal cord is SLEA-FREE.

Regional-level detail (not wired as prose — consult references)::

    # The spinal cord's regional segments are the PROSPECTIVE
    # structural children. The horn / column / lamina detail is
    # prose:
    #   cervical    -> upper limb (cervical enlargement, C5-T1)
    #   thoracic    -> trunk; IML (T1-L2, sympathetic)
    #   lumbar      -> lower limb (lumbar enlargement, L1-S3)
    #   sacral      -> pelvic; parasympathetic (S2-S4); Onuf's
    #   coccygeal   -> vestigial
    #
    # Do not attempt to resolve horns, columns, or Rexed laminae
    # as sub-paths of the spinal_cord container unless the tree
    # explicitly wires them.

Rexed lamina detail (not wired — consult references)::

    # The spinal cord gray matter is classified by the Rexed
    # laminae (I-X) — analogous to Brodmann areas for cortex:
    #   I-VI   -> dorsal horn (sensory)
    #   VII    -> intermediate gray (IML, Clarke's column,
    #             sacral parasympathetic)
    #   VIII-IX -> ventral horn (motor)
    #   X      -> gray commissure
    #
    # Do not attempt to resolve these as sub-paths.

Tract detail (not wired — consult references)::

    # The spinal cord white matter contains ascending and
    # descending tracts:
    #   dorsal column   -> DCML (proprioception, vibration)
    #   lateral column  -> corticospinal (motor),
    #                      spinothalamic (pain, temperature),
    #                      spinocerebellar (unconscious
    #                      proprioception), rubrospinal
    #   ventral column  -> anterior corticospinal,
    #                      anterior spinothalamic,
    #                      vestibulospinal, reticulospinal
    #
    # Do not attempt to resolve these as sub-paths.

Bilateral / regional iteration (recommended consumer pattern —
VERIFY against the tree)::

    # If the tree wires REGIONAL segments as children:
    for region in ("cervical", "thoracic", "lumbar", "sacral"):
        path = f"spinal_cord.{region}"
        # resolve path through the memory/recall layer

    # If the tree wires LEFT / RIGHT halves as children (less
    # standard, but possible given the tree's hemisphere
    # convention):
    # for side in ("left", "right"):
    #     for region in ("cervical", "thoracic", "lumbar", "sacral"):
    #         path = f"spinal_cord.{side}.{region}"
    #         # resolve path through the memory/recall layer

References
----------
*   **Rexed laminae — the canonical cytoarchitectonic
    classification:** Rexed, B. (1952). "The cytoarchitectonic
    organization of the spinal cord in the cat." *Journal of
    Comparative Neurology* 96:414–495. (Laminae I–X.)
*   **Rexed laminae — the definitive atlas:** Rexed, B. (1954).
    "A cytoarchitectonic atlas of the spinal cord in the cat."
    *Journal of Comparative Neurology* 100:297–379.
*   **Spinal cord anatomy — the definitive text / atlas:**
    Watson, C., Paxinos, G., Kayalioglu, G. (2009). *The Spinal
    Cord: A Christopher and Dana Reeve Foundation Text and
    Atlas*. Elsevier. (The standard reference for segmental
    organization, horns, columns, and tracts.)
*   **Spinal cord — Gray's Anatomy:** Standring, S. (2020).
    *Gray's Anatomy: The Anatomical Basis of Clinical
    Practice*, 42nd ed. Elsevier. (The canonical anatomical
    reference.)
*   **Spinal cord — organization:** Brown, A.G. (1981).
    *Organization in the Spinal Cord: The Anatomy and
    Physiology of Identified Neurones*. Springer.
*   **Sensory mechanisms:** Willis, W.D., Coggeshall, R.E.
    (2004). *Sensory Mechanisms of the Spinal Cord*, 3rd ed.
    Kluwer / Plenum. (Ascending sensory systems; dorsal horn
    physiology.)
*   **Spinal cord injury — the canonical pathophysiology:**
    Hulsebosch, C.E. (2002). "Recent advances in
    pathophysiology and treatment of spinal cord injury."
    *Trends in Neurosciences* 25:114–119.
*   **Spinal cord injury — clinical / cellular:**
    Davidoff, R.A. (1996). "Cellular neurobiology of spinal
    cord injury." *Neurologic Clinics* 14:571–585.
*   **Locomotor pattern generation:** Dietz, V. (2010).
    "Behavior of spinal neurons deprived of supraspinal
    input." *Nature Reviews Neurology* 6:167–175. (Spinal
    CPGs and locomotor training.)
*   **Conus vs. cauda equina:** Podnar, S. (2012). "Conus
    medullaris and cauda equina syndromes." *Handbook of
    Clinical Neurology* 109:655–661. (The canonical
    distinction.)
*   **Brown-Séquard syndrome:** Brown-Séquard, C.É. (1850).
    "De la transmission croisée des impressions sensitives
    par la moelle épinière." *Comptes Rendus de la Société
    de Biologie* 2:33–34. (The original hemisection
    description.)
*   **ALS — the canonical motor-neuron degeneration:**
    Rowland, L.P., Shneider, N.A. (2001). "Amyotrophic
    lateral sclerosis." *New England Journal of Medicine*
    344:1688–1700.
*   **SMA — the canonical lower motor neuron disorder:**
    Crawford, T.O., Pardo, C.A. (1996). "The
    neurobiology of childhood spinal muscular atrophy."
    *Neurobiology of Disease* 3:97–110.
*   **Poliomyelitis — the canonical viral motor-neuron
    disorder:** Bodian, D. (1949). "Histopathologic basis
    of clinical manifestations of poliomyelitis." *American
    Journal of Medicine* 6:563–578.
*   **Syringomyelia:** Milhorat, T.H. (2000). "Classification
    of syringomyelia based on magnetic resonance imaging
    criteria." *Neurosurgery* 47:1414–1424.
*   **SLEA (contrast — the spinal cord is not included):**
    Alheid, G.F., Heimer, L. (1988). "New perspectives in
    basal forebrain organization of special relevance for
    neuropsychiatric disorders." *Neuroscience* 27:1–39.
    (SLEA continuum — BNST, central nucleus, ventral
    pallidum, nucleus accumbens; NOT the spinal cord.)
*   **Standard spinal cord neuroanatomy:** Brodal, A. (2010).
    *The Central Nervous System: Structure and Function*,
    4th ed. (Spinal cord in overview.)
*   NeuroNames — Spinal cord; FMA — Spinal cord.
"""