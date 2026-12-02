"""
infrastructure.brainparts.spinal_cord.white_matter
===================================================

Anatomical Hierarchy
--------------------
::

    brainparts
    └── spinal_cord
        ├── gray_matter
        └── white_matter   <-- THIS MODULE

**Primary synonym:** Spinal cord white matter; spinal white; the
**outer neural tissue** of the cord; the **funicular** tissue of
the spinal cord; the **tract-bearing** tissue of the cord; the
**myelinated axon** tissue of the spinal cord.
**Cytoarchitectonic designation:** **Not a Brodmann area.**
White matter has **no cytoarchitectonic classification** —
there are **no cell bodies** in white matter, so the
**Brodmann / Rexed** schemes **do not apply**. White matter is
**classified by TRACT** — the **funiculus** (dorsal, lateral,
ventral) and the **named ascending / descending pathways**
within it (dorsal column, spinothalamic, corticospinal, etc.).
The **funiculi** and **tracts** are documented as **prose** or
as **prospective structural children of the left / right
modules** (per the tree convention, once the left / right
modules are wired).
**Part of:** The **spinal_cord** container — the **outer neural
tissue** of the cord, **surrounding the gray matter**, and
**enclosed by** the **meninges**.
**Structural parent:** ``.../spinal_cord/`` → **direct child**
of the spinal_cord container. **The structural sibling is
``gray_matter``** (``.../spinal_cord/gray_matter/``).
**Structural children:** **left** and **right** (two) — the
**hemispheric halves** of the white matter. **The funiculi**
(dorsal, lateral, ventral) and the **named tracts** are
documented as **prose at the container level**, and as
**prospective structural children of each left / right module**
(verify against the tree once the left / right modules are
produced).
**Boundary status (NOT the gray matter — the SIBLING tissue
type):** **Boundary case — the white matter is NOT the gray
matter.** The **gray matter**
(``.../spinal_cord/gray_matter/``) is the **inner** tissue of
the cord — **neuronal cell bodies**, **dendrites**,
**synapses**, and **unmyelinated / thinly myelinated** fibers,
organized into the **horns** and **Rexed laminae**. The **white
matter** (here) is the **outer** tissue — **myelinated axons**
in the **funiculi** (dorsal, lateral, ventral) forming the
**ascending and descending tracts**. **They are DIFFERENT
TISSUE TYPES** — the **white matter** contains the
**long-distance axons** (the **tracts**); the **gray matter**
contains the **neurons** (and the **synapses**). Consumers must
**not** conflate the two — the **cord's white matter is OUTER**
and the **gray matter is INNER** — see *Boundary status — the
GRAY-INNER / WHITE-OUTER inversion*.
**Boundary status (NOT the cerebral cortex white matter — the
organization is INVERTED):** **Boundary case — the spinal cord
white matter is NOT the cerebral cortex white matter.** Both
are **white matter** (myelinated axons), but their **structural
organization is INVERTED**:
*   **Cerebral cortex** — **gray matter OUTER** (the cortical
    ribbon) and **white matter INNER** (the subcortical white
    matter).
*   **Spinal cord** — **gray matter INNER** (the horns around
    the central canal) and **white matter OUTER** (the
    funiculi).
**The spinal cord white matter is NOT a subcortical white-matter
mass** — it is a **peripheral sheath** of myelinated axons
**surrounding the central gray matter**. Consumers must **not**
import the **cortical gray-outside / white-inside pattern** into
the spinal cord — the **cord inverts it**.
**Boundary status (NOT the basal ganglia white matter, the
cerebellar white matter, or the cerebral white-matter tracts —
different structures):** **Boundary case — the spinal cord
white matter is NOT the basal ganglia white matter (internal
capsule, external capsule), the cerebellar white matter (arbor
vitae), or the cerebral white-matter tracts (corpus callosum,
association fibers).** Those are **different anatomical
structures** in **different CNS divisions** — the **internal
capsule** and **corpus callosum** are **forebrain**
white-matter structures; the **cerebellar white matter** is a
**hindbrain** structure. "**White matter**" is a **tissue-type
descriptor** — it does **not** make these structures the same.
Consumers must **not** conflate the spinal cord white matter
with **any other white-matter structure** — the **spinal white
matter** is the **segmental ascending / descending tract**
tissue of the cord.
**Boundary status (NOT the dorsal horn, ventral horn, lateral
horn, or gray commissure — those are GRAY matter):** **Boundary
case — the white matter is NOT the dorsal horn, ventral horn,
lateral horn, or gray commissure.** Those are **gray-matter**
structures — **neuronal cell bodies** within the cord's **inner**
tissue. The **white matter** (here) is the **outer** tissue —
**myelinated axons** surrounding the gray matter. Consumers
must **not** conflate the **white matter** (outer, axons) with
the **horns / laminae** (inner, cell bodies).
**Boundary status (NOT the meninges — the coverings are separate
structures):** **Boundary case — the white matter is NOT the
meninges.** The **meninges** — **dura mater**, **arachnoid
mater**, **pia mater** — are the **connective-tissue coverings**
of the cord. The **white matter** is the **outer neural tissue**
**enclosed by** the **pia mater** (the innermost meningeal
layer). Consumers must **not** conflate the **white matter**
(neural tissue) with the **meninges** (connective-tissue
coverings) — the **meninges** are the **coverings**; the
**white matter** is the **outer neural tissue**.
**Boundary status (NOT the spinal nerves, DRGs, or sympathetic
chain — those are PNS):** **Boundary case — the white matter is
NOT the spinal nerves, the dorsal root ganglia (DRGs), or the
sympathetic chain.** Those are **peripheral nervous system
(PNS)** structures — the **spinal nerves** and **DRGs** are
**outside** the cord, and the **sympathetic chain** is
**bilateral to the vertebral column**. The **white matter** is
**central nervous system (CNS)** — the **dorsal root** and
**ventral root** are the **PNS-CNS transition zone**. Consumers
must **not** conflate the **white matter** (CNS) with the
**PNS structures** that **interface** with it.
**Boundary status (NOT the central canal or the CSF — the canal
is a fluid space WITHIN the gray matter):** **Boundary case —
the white matter is NOT the central canal or the CSF.** The
**central canal** is the **CSF-filled ependymal-lined space**
at the **center of the gray matter** — the **caudal
continuation** of the ventricular system. The **CSF** is the
**fluid** in the **subarachnoid space** and the **central
canal**. The **white matter** is the **outer neural tissue** of
the cord. Consumers must **not** conflate the **white matter**
(neural tissue) with the **central canal / CSF** (fluid spaces).
**Boundary status (NOT any single white-matter tract — the
tracts are COMPONENTS of the white matter):** **Boundary case —
the white matter is NOT the corticospinal tract, the
spinothalamic tract, the dorsal column, or any other single
white-matter tract.** The **corticospinal tract** (in the
lateral and anterior funiculi) is the **descending motor**
pathway; the **spinothalamic tract** (in the lateral and
ventral funiculi) is the **ascending pain / temperature**
pathway; the **dorsal columns** (in the dorsal funiculus) are
the **ascending proprioception / vibration / fine touch**
pathway. These are **fiber tracts WITHIN the white matter** —
**components**, not the whole white matter. The **white matter**
(here) is the **container** that **contains** the tracts. The
**tracts** are documented as **prose** at the container level,
and as **prospective structural children** of each
**left / right** module (verify against the tree).
Consumers must **not** conflate the **white matter** with any
single **tract** — the **tracts are components**; the **white
matter is the container**.
**Boundary status (NOT a single funiculus — the funiculi are
COMPONENTS of the white matter):** **Boundary case — the white
matter is NOT the dorsal funiculus, the lateral funiculus, or
the ventral funiculus.** The **dorsal funiculus** (containing
the dorsal columns), the **lateral funiculus** (containing the
lateral corticospinal, spinothalamic, rubrospinal,
spinocerebellar, and other tracts), and the **ventral
funiculus** (containing the anterior corticospinal, ventral
spinothalamic, vestibulospinal, reticulospinal, and
tectospinal tracts) are **regional subdivisions** of the white
matter — **components**, not the whole. The **white matter**
(here) is the **container** that **contains** the funiculi.
Consumers must **not** conflate the **white matter** with any
single **funiculus** — the **funiculi are components**; the
**white matter is the container**.
**Boundary status (NOT a single uniform region — REGIONAL,
FUNICULAR, and TRACT-LEVEL heterogeneity):** **Boundary case —
the white matter is NOT a single uniform region.** The white
matter varies **regionally**:
*   **Cervical** — the **largest white-matter volume**
    (the most ascending / descending fibers — all tracts
    from the sacral and lumbar levels have accumulated;
    the corticospinal and dorsal column tracts are at their
    thickest).
*   **Thoracic** — **intermediate** white-matter volume.
*   **Lumbar** — **smaller** white-matter volume (fewer
    ascending fibers from the sacral levels; the
    corticospinal and dorsal column tracts have already
    terminated).
*   **Sacral** — the **smallest** white-matter volume (only
    the tracts that **terminate** at or **originate** from
    the sacral cord remain).
**And funicular-level** — the **dorsal funiculus** contains
the **dorsal columns** (ascending); the **lateral funiculus**
contains the **lateral corticospinal, spinothalamic,
rubrospinal, spinocerebellar, and other tracts** (mixed
ascending and descending); the **ventral funiculus** contains
the **anterior corticospinal, ventral spinothalamic,
vestibulospinal, reticulospinal, and tectospinal tracts**.
**And tract-level** — the **asymmetry of the tracts** (some
ascending, some descending, some crossed, some uncrossed) is
the **functional heterogeneity** of the white matter.
Consumers must **not** treat the white matter as a **single
uniform region** — it is a **regionally, funicularly, and
tract-level heterogeneous** tissue.
**Boundary status (NOT the anterior white commissure or the
posterior white commissure — the commissures are CROSSING
fibers WITHIN the white matter):** **Boundary case — the white
matter is NOT the anterior white commissure or the posterior
white commissure.** The **anterior white commissure** is the
**white-matter crossing** in the ventral cord where the
**spinothalamic** and **anterior corticospinal** fibers
**cross the midline**; the **posterior white commissure** is
a **small** white-matter crossing just **ventral to the dorsal
columns**. **Both are COMMISSURAL components within the white
matter** — not the whole white matter. Consumers must **not**
conflate the **white matter** with the **commissures** — the
**commissures are crossing components**; the **white matter is
the container**.
**Boundary status (NOT a SLEA component — the spinal cord white
matter is outside the extended amygdala):** **Boundary case —
the spinal cord white matter is SLEA-FREE.** The **SLEA
continuum** includes the **central nucleus** (amygdala), the
**BNST**, the **ventral pallidum**, and the **nucleus
accumbens** — all **forebrain** structures. The **spinal cord
white matter** is the **segmental tract tissue** of the cord —
it is **not** an extended-amygdala component, and it carries
**no SLEA warning**. Consumers must **not** import the SLEA
warning into the spinal cord white matter.

Overview
--------
The spinal cord white matter is the **outer neural tissue** of
the **spinal cord** — the **myelinated axon** tissue that
**surrounds the gray matter** and is **enclosed by** the
**meninges**. It is a **structural child** of the
**spinal_cord** container, **sibling** to the **gray_matter**,
with **left** and **right** as its own **structural children**.
It is the **CNS substrate** of **ascending sensory transmission**
(dorsal columns, spinothalamic, spinocerebellar), **descending
motor transmission** (corticospinal, rubrospinal,
vestibulospinal, reticulospinal, tectospinal), and the
**propriospinal** local / intersegmental coordination.

**The white matter is OUTER, the gray matter is INNER — the
OPPOSITE of the cerebral cortex.** The **cerebral cortex** has
**gray matter outside** (the cortical ribbon) and **white matter
inside** (the subcortical white matter). The **spinal cord
inverts this** — **white matter is OUTER** (the funiculi) and
**gray matter is INNER** (the horns around the central canal).
This is the **most consequential organizational inversion** for
the spinal white — consumers must **not** import the **cortical
gray-outside / white-inside pattern** into the spinal cord.

**The white matter contains ASCENDING and DESCENDING tracts —
the long-distance highways of the CNS.** The **ascending** tracts
(**dorsal columns, spinothalamic, spinocerebellar,
spinoreticular, spinomesencephalic**) carry **sensory**
information **from the cord UP to the brain**; the
**descending** tracts (**corticospinal, rubrospinal,
vestibulospinal, reticulospinal, tectospinal**) carry
**motor** commands **from the brain DOWN to the cord**. The
**white matter** is the **fiber infrastructure** that connects
the cord to the brain and to itself.

**The white matter is NOT a single uniform region — it is
REGIONALLY, FUNICULARLY, and TRACT-LEVEL heterogeneous.** The
**cervical** white matter has the **largest volume** (the most
accumulated ascending / descending fibers); the **sacral**
white matter has the **smallest volume** (only the tracts that
terminate / originate at the sacral cord remain). The **dorsal
funiculus** (dorsal columns), **lateral funiculus** (mixed
ascending / descending), and **ventral funiculus** (ventral
tracts) are **functionally distinct regions**. The
**individual tracts** differ in **direction** (ascending vs.
descending), **crossing** (crossed vs. uncrossed), and
**function** (sensory vs. motor vs. proprioceptive).

**The white matter is a CNS structure — NOT the PNS.** The
**spinal nerves**, **DRGs**, and **sympathetic chain** are
**PNS** structures that **interface** with the cord at the
**dorsal and ventral rootlets** — the **CNS-PNS transition
zone**. The **white matter** is **CNS** — the **dorsal root**
brings **primary afferents** into the **dorsal horn** (gray
matter) and **collateral branches** into the **dorsal column**
(white matter); the **ventral root** carries **motor axons**
out from the **ventral horn** (gray matter). Consumers must
**not** conflate the **white matter** (CNS) with the **PNS
structures** that **interface** with it.

**The white matter is SLEA-FREE.** It is the **segmental tract
tissue** of the cord — not an extended-amygdala component, and
it carries **no SLEA warning**.

Funiculus / Tract Composition (prose at the container level —
prospective structural children of the left / right modules)
-----------------------------------------------------------------
The white matter is **subdivided** into **three funiculi**
(dorsal, lateral, ventral) — each containing **named tracts**.
The funiculi and tracts are documented as **prose** at the
container level, and as **prospective structural children** of
each **left / right** module (once those are wired).

*   **Dorsal funiculus** — the **dorsal column** — the
    **ascending** fine touch / vibration / conscious
    proprioception pathway. Contains the **fasciculus
    gracilis** (medial — lower limb / lower body — the
    **sacral and lower lumbar** levels' fibers) and the
    **fasciculus cuneatus** (lateral — upper limb / upper
    body — the **T6 and above** levels' fibers).

*   **Lateral funiculus** — a **mixed** ascending /
    descending region:
    - **Lateral corticospinal tract** — **descending**
      motor (from the **contralateral** motor cortex — the
      **right** cortex for the **left** lateral
      corticospinal tract).
    - **Spinothalamic tract** — **ascending** pain /
      temperature (from the **contralateral** dorsal horn
      — the **right** dorsal horn for the **left**
      spinothalamic tract).
    - **Rubrospinal tract** — **descending** motor (from
      the **red nucleus** — flexor bias).
    - **Dorsal spinocerebellar tract** — **ascending**
      unconscious proprioception (from **Clarke's column**
      in lamina VII).
    - **Ventral spinocerebellar tract** — **ascending**
      unconscious proprioception (from **spinal border
      cells** in the ventral horn region).
    - **Spinoreticular tract** — **ascending** arousal /
      autonomic.
    - **Spinomesencephalic tract** — **ascending** PAG —
      pain modulation.

*   **Ventral funiculus** — the ventral tracts:
    - **Anterior corticospinal tract** — **descending**
      motor (the **~10% uncrossed** component — from the
      **ipsilateral** motor cortex).
    - **Ventral spinothalamic tract** — **ascending** pain
      / temperature (from the **contralateral** dorsal
      horn).
    - **Vestibulospinal tract** — **descending** motor
      (from the **vestibular nuclei** — postural tone).
    - **Reticulospinal tract** — **descending** motor
      (from the **brainstem reticular formation** — axial
      tone, locomotion).
    - **Tectospinal tract** — **descending** motor (from
      the **superior colliculus** — orienting head / neck
      movements).

*   **Anterior white commissure** — the **crossing** fibers
    (spinothalamic, anterior corticospinal) — the
    **structural basis** of the **contralateral** sensory /
    motor organization. **A component of the white matter**,
    not a funiculus.

*   **Posterior white commissure** — a **small** white-matter
    crossing **ventral** to the dorsal columns. **A component
    of the white matter**, not a funiculus.

**These funiculi, tracts, and commissures are prose at the
container level, and prospective structural children of each
left / right module.** The tree wires the **white_matter** as
a **container** whose children are **left** and **right**.
Consumers that need **funiculus-level** or **tract-level**
resolution should consult the **left / right** modules (once
produced) or the references (Watson et al., 2009; Brodal,
2010).

Function in the Human Brain
---------------------------
The white matter's functions are **long-distance axonal
transmission** — **ascending sensory, descending motor, and
propriospinal intersegmental**:

*   **Ascending Sensory Transmission (Cord → Brain):** The
    **dorsal columns** (dorsal funiculus) carry **fine touch,
    vibration, and conscious proprioception** from the
    **primary afferents** to the **medulla** (nucleus
    gracilis / cuneatus). The **spinothalamic tract** (lateral
    and ventral funiculi) carries **pain and temperature**
    from the **contralateral dorsal horn** to the
    **thalamus** (VPL) → **somatosensory cortex**. The
    **spinocerebellar tracts** (lateral funiculus) carry
    **unconscious proprioception** to the **cerebellum**.

*   **Descending Motor Transmission (Brain → Cord):** The
    **corticospinal tract** (lateral and anterior funiculi)
    carries **voluntary motor** commands from the **motor
    cortex** to the **ventral horn** motor neurons. The
    **rubrospinal tract** (lateral funiculus) carries
    **flexor-biased** motor commands from the **red
    nucleus**. The **vestibulospinal tract** (ventral
    funiculus) carries **postural tone** from the
    **vestibular nuclei**. The **reticulospinal tract**
    (ventral funiculus) carries **axial tone and locomotion**
    from the **brainstem reticular formation**. The
    **tectospinal tract** (ventral funiculus) carries
    **orienting head / neck** commands from the **superior
    colliculus**.

*   **Propriospinal Intersegmental Coordination:** The
    **propriospinal fibers** — short intersegmental axons
    in the **lateral and ventral funiculi** — **connect
    adjacent segments** and **coordinate multisegmental
    reflexes and locomotor pattern generation** (the
    **crossed propriospinal fibers** coordinate the left and
    right **CPGs**).

*   **NOT a neuronal cell body region, NOT a synaptic
    integration region, NOT a higher-order processing
    center.** The white matter is **axonal transmission
    tissue** — **NOT** the **gray matter** (neurons and
    synapses), **NOT** the **cortex** (higher-order
    processing), and **NOT** the **basal ganglia** or
    **cerebellum** (motor coordination). The **white matter**
    is the **fiber infrastructure** — the **long-distance
    highways** — between the cord and the brain, and between
    cord segments.

**The unifying theme:** the spinal cord white matter is the
**outer, tract-bearing** tissue of the cord — the
**ascending / descending / propriospinal** fiber
infrastructure that connects the cord to the brain and to
itself. It is **SLEA-free**, **CNS**, and **NOT the PNS** —
and it **inverts the cerebral cortex's gray-outside /
white-inside organization**.

Associated Disorders
--------------------
The white matter has **strong, named clinical associations** —
**multiple sclerosis**, **ALS**, **subacute combined
degeneration**, and **spinal cord injury** are the canonical
associations:

*   **Multiple Sclerosis (Demyelinating — the canonical
    white-matter disorder):** **Demyelinating plaques** in
    the **white-matter tracts** — producing **sensory /
    motor / autonomic** deficits **by tract**
    (corticospinal, dorsal column, spinothalamic).
    **Cervical cord** is the **most common** site. **The
    white matter is the canonical target tissue** of MS.

*   **Amyotrophic Lateral Sclerosis (ALS — the canonical
    motor-tract degeneration):** **Upper and lower motor
    neuron** degeneration — **corticospinal tract** (lateral
    column, white matter) and **ventral horn** (alpha motor
    neurons, gray matter) — producing **progressive
    weakness, atrophy, and spasticity**. **The corticospinal
    tract (white matter) is the upper motor neuron
    component** of ALS — **"lateral sclerosis"** refers to
    the **hardening (sclerosis) of the lateral
    corticospinal tract** in the white matter.

*   **Subacute Combined Degeneration (Vitamin B12 deficiency
    — the canonical combined-tract disorder):** **Vitamin
    B12 deficiency** produces **demyelination** of the
    **dorsal columns** (loss of proprioception / vibration
    → sensory ataxia, Romberg sign) and the **lateral
    corticospinal tracts** (spastic weakness, Babinski
    sign) — the **"combined"** refers to the **two
    white-matter tracts** involved. **The white matter is
    the canonical target tissue** of B12 deficiency.

*   **Tabes Dorsalis (Dorsal Column — the canonical
    dorsal-column disorder):** **Neurosyphilis**-related
    **dorsal column** degeneration — producing **impaired
    proprioception / vibration**, **sensory ataxia**, and
    the **Romberg sign**. **The dorsal columns (white
    matter) are the primary degeneration site** in tabes
    (the dorsal roots are also involved).

*   **Spinal Cord Injury (Traumatic — tract-specific
    deficits by level and pattern):** **Traumatic injury**
    produces **tract-specific deficits** by **level** and
    **pattern**:
    - **Central cord syndrome** — **corticospinal** and
      **spinothalamic** deficits, **greater upper than
      lower limbs** (the cervical corticospinal fibers
      for the upper limb are **more medial** — closer to
      the gray matter — so they are **more vulnerable**
      in a central cord contusion).
    - **Brown-Séquard syndrome** — **ipsilateral**
      corticospinal and dorsal column deficits;
      **contralateral** spinothalamic deficits.
    - **Anterior cord syndrome** — **corticospinal and
      spinothalamic** deficits with **dorsal column
      sparing** (the anterior cord is supplied by the
      **anterior spinal artery**; the dorsal columns
      are supplied by the **posterior spinal
      arteries**).
    - **Posterior cord syndrome** — **dorsal column**
      deficits with **corticospinal and spinothalamic
      sparing** (rare — the posterior cord is supplied
      by the **posterior spinal arteries**).
    **The white-matter tracts** determine the **tract-level
    deficit pattern** in each syndrome.

*   **Leukodystrophies (Hereditary white-matter disorders
    — the canonical genetic white-matter diseases):**
    **Metachromatic leukodystrophy** (arylsulfatase A
    deficiency), **Krabbe disease** (galactocerebrosidase
    deficiency), **adrenoleukodystrophy** (ABCD1
    mutation), and **Pelizaeus-Merzbacher disease**
    (PLP1 mutation) are **hereditary white-matter
    disorders** — **myelin** abnormalities producing
    **progressive motor and cognitive decline**. **The
    spinal cord white matter** is **involved** in several
    of these (especially **adrenoleukodystrophy** and
    **Krabbe**).

*   **B12 / Copper / Nitrous Oxide Toxicity (Subacute
    Combined Degeneration — nutritional / toxic
    white-matter disorders):** Beyond **B12 deficiency**,
    **copper deficiency** and **chronic nitrous oxide**
    exposure produce **subacute combined degeneration**-
    like syndromes — **dorsal column and corticospinal
    tract** involvement. **The white matter** is the
    **primary target tissue**.

*   **HIV Vacuolar Myelopathy (Vacuolar myelopathy —
    the canonical HIV-related white-matter disorder):**
    **HIV** produces **vacuolar degeneration** of the
    **lateral and dorsal white-matter tracts** —
    **spastic weakness, sensory ataxia, and bladder
    dysfunction** — the **spinal cord white matter** is
    the **primary site**.

*   **NOT the substrate for the following:** The white
    matter is **not** the substrate for **Parkinson's
    disease** (SNc), **Huntington's disease** (striatum),
    **Alzheimer's disease** (hippocampus, nucleus
    basalis), **Kluver-Bucy syndrome** (amygdala), or
    **progressive supranuclear palsy** (SNr / STN). Its
    clinical relevance is **tract-mediated** — **sensory,
    motor, autonomic, and proprioceptive** — with
    **multiple sclerosis, ALS, and subacute combined
    degeneration** as the **canonical** white-matter
    associations.

Laterality / Midline Notes
--------------------------
The white matter is a **MIDLINE-CONTIGUOUS structure with
BILATERAL SYMMETRY** — and it carries **NO lateralization
warning**:

*   **Midline-Contiguous, Bilaterally Symmetric:** The white
    matter of the **left and right halves** of the cord are
    **joined** at every segment by the **anterior white
    commissure** (crossing spinothalamic and anterior
    corticospinal fibers) and the **posterior white
    commissure** (small, just ventral to the dorsal columns).
    The **two halves** are **structurally continuous** across
    the midline — **not fully independent** in the way the
    **cerebral hemispheres** (connected only by the corpus
    callosum) are.

*   **Structural Wiring (Verify Against Tree):** The tree
    wires the white matter as a **container** with **left**
    and **right** structural children (confirmed by the
    tree's `white_matter/right/` path). The **funiculi** and
    **named tracts** are **prose** at the container level,
    and **prospective structural children** of each
    **left / right** module.

*   **Crossed / Uncrossed Tract Laterality (the canonical
    cord-white pattern):** The white matter tracts follow
    the **cord's specific crossing patterns**:
    - **Dorsal columns** — **uncrossed** in the cord (cross
      in the **medulla** as the **internal arcuate
      fibers**).
    - **Spinothalamic tract** — **crossed in the cord** (at
      the **anterior white commissure**, at the segment of
      entry).
    - **Lateral corticospinal tract** — **crossed at the
      medulla** (the **right** cortex → the **left**
      lateral corticospinal tract).
    - **Anterior corticospinal tract** — **uncrossed** in
      the cord (the **~10%** ipsilateral component — from
      the **left** cortex to the **left** anterior
      corticospinal tract).
    - **Spinocerebellar tracts** — **dorsal** is
      **uncrossed**; **ventral** is **crossed** (then
      crosses back in the cerebellum).
    The **laterality patterns are mixed** — **each tract
    has its own crossing pattern**. Consumers must **not**
    assume a single "cord-white laterality" pattern.

*   **Functional Symmetry (NO Cortical-Style Lateralization):**
    The left and right white matter are **functionally
    symmetric** — same **tracts**, same **crossing
    patterns**, same **functional systems**. There is **no
    left/right functional asymmetry** in the white matter
    that would warrant a **cortical-style lateralization
    warning**. Consumers must **not** import a **cortical
    lateralization warning** into the white matter.

*   **NO SLEA Warning of their own:** The white matter is
    **SLEA-FREE** — it carries **no SLEA warning**. Consumers
    must **not** import the **SLEA warning** into the white
    matter.

**A consumer that assumes "white matter is a paired
structure" will be partially right** — the **commissures**
mean the two halves are **anatomically contiguous** at every
segment. The **functional** subdivision is **funicular**
(dorsal / lateral / ventral) and **tract-level** (named
pathways), **not sided**.

Design Contract
---------------
*   **No side effects on import.** Pure namespace.
*   **OUTER TISSUE of the spinal cord — enclosing the gray
    matter.** The white matter is **peripheral** (the
    funiculi) — the **inverse** of the cerebral cortex's
    gray-outside / white-inside organization.
*   **No cross-system imports.** This module does **not**
    import from ``.../spinal_cord/gray_matter/``,
    ``.../spinal_cord/central_canal/`` (if wired),
    ``.../cerebral_hemispheres/.../subcortical/...`` (the
    subcortical white-matter structures), ``.../cerebellum/``
    (if wired), ``.../peripheral_nervous_system/``, or any
    other container. The white matter's relationships to the
    **gray matter** (sibling tissue type), the **meninges**
    (enclosing coverings), the **central canal** (fluid space
    within the gray matter), the **funiculi** and **tracts**
    (prospective structural children of the left / right
    modules), the **commissures** (midline crossing
    components), the **spinal nerves / DRGs / sympathetic
    chain** (PNS interface), and the **other white-matter
    structures** (cortical, cerebellar, basal ganglia) are
    documented as **prose and boundary data**, not as
    structural parents or children.
*   **No hormone imports.** Dependency DAG unchanged:
    ``chemicals_hormones → memory → brainparts``.
*   **Container module — structural children are `left` and
    `right`.** The **funiculi** (dorsal, lateral, ventral)
    and the **named tracts** are **prose** at the container
    level, and **prospective structural children** of each
    **left / right** module (once those are wired).
*   **WHITE MATTER — NOT the gray matter.** The **white
    matter** contains **long-distance axons** (the tracts);
    the **gray matter** contains **neurons and synapses**.
    Consumers must **not** conflate the two.
*   **WHITE-OUTER / GRAY-INNER — the OPPOSITE of the cerebral
    cortex.** The **cord inverts** the **cortical
    gray-outside / white-inside** organization.
*   **NOT the cerebral cortex white matter, the basal ganglia
    white matter, the cerebellar white matter, or the
    cerebral white-matter tracts.** "**White matter**" is a
    **tissue-type descriptor** — it does **not** make these
    structures the same.
*   **NOT the dorsal horn, ventral horn, lateral horn, or
    gray commissure.** Those are **gray-matter** structures —
    the **white matter** is the **outer** tissue.
*   **NOT the meninges.** The **meninges** are the
    **coverings**; the **white matter** is the **enclosed
    neural tissue**.
*   **NOT the central canal or the CSF.** The **canal** and
    **CSF** are **fluid spaces** — the **white matter** is
    the **neural tissue**.
*   **NOT the spinal nerves, DRGs, or sympathetic chain.**
    Those are **PNS** structures — the **white matter** is
    **CNS**.
*   **NOT a single tract.** The **corticospinal**,
    **spinothalamic**, **dorsal column**, and other
    **tracts** are **components**, not the **white matter
    itself**.
*   **NOT a single funiculus.** The **dorsal, lateral, and
    ventral funiculi** are **components**, not the **white
    matter itself**.
*   **NOT the anterior or posterior white commissure.** Those
    are **crossing components** — the **white matter** is the
    **container**.
*   **NOT a single uniform region — REGIONAL, FUNICULAR, and
    TRACT-LEVEL heterogeneity.** The **cervical > thoracic
    > lumbar > sacral** volume gradient, the **dorsal /
    lateral / ventral funicular** subdivision, and the
    **individual tract** functions (ascending / descending /
    crossed / uncrossed) are **prose**, not structural
    children.
*   **SLEA-FREE — no extended-amygdala relationship.** The
    white matter is **not** an extended-amygdala component.
*   **No ``AREA_PATHS`` hop.** The white matter is a
    **container** under the spinal_cord, not a cross-listed
    leaf.
*   **No nested cross-listing.** The white matter has no
    nested dual-framing module. It is a **container**.
*   **Laterality — midline-contiguous, bilaterally
    symmetric.** The **commissures** join the left and right
    halves — they are **anatomically contiguous**, **not
    functionally lateralized**. The **only laterality
    facts** are the **per-tract crossing patterns** (dorsal
    column uncrossed in the cord; spinothalamic crossed in
    the cord; lateral corticospinal crossed at the medulla;
    anterior corticospinal uncrossed; dorsal spinocerebellar
    uncrossed; ventral spinocerebellar double-crossed). No
    **lateralization warning** of their own.
*   **Structural parity with the gray_matter container —
    strict parallel structure.** The **white_matter** and
    **gray_matter** containers are **structurally
    parallel** — same **left / right** children, same
    **midline-contiguous** relationship via the
    **commissures**, same **SLEA-free** status, same **no
    lateralization warning**.

Usage
-----
Resolve by path::

    from infrastructure.brainparts.spinal_cord import white_matter

Or by fully-qualified path string::

    path = (
        "spinal_cord.white_matter"
    )

**Do not** assume the white matter is the **gray matter**. The
**gray matter** is the **inner** tissue (**neuronal cell
bodies** — the horns and laminae); the **white matter** is the
**outer** tissue (**myelinated axons** — the funiculi and
tracts).

**Do not** assume the white matter is **any single tract** —
the **corticospinal**, **spinothalamic**, **dorsal column**,
and other **tracts** are **components** of the white matter,
not the whole.

**Do not** assume the white matter is **any single
funiculus** — the **dorsal**, **lateral**, and **ventral
funiculi** are **components** of the white matter, not the
whole.

**Do not** assume the white matter is the **anterior white
commissure** or the **posterior white commissure**. Those are
**crossing components** of the white matter, not the whole.

**Do not** assume the white matter is the **cerebral cortex
white matter**, the **basal ganglia white matter**, the
**cerebellar white matter**, or the **cerebral white-matter
tracts**. "**White matter**" is a **tissue-type descriptor**
— it does **not** make these structures the same.

**Do not** assume the white matter is the **dorsal horn**,
**ventral horn**, **lateral horn**, or **gray commissure**.
Those are **gray-matter** structures.

**Do not** assume the white matter is the **meninges**,
**central canal**, **CSF**, **spinal nerves**, **DRGs**, or
**sympathetic chain**. Those are **coverings, fluid spaces,
or PNS structures** — the **white matter** is the **enclosed
CNS neural tissue**.

**Do not** import the **SLEA warning** into the white matter.
**The white matter is SLEA-FREE** — it is **not** an
extended-amygdala component.

**Do not** assume the white matter is a **left/right
lateralized structure**. The **commissures** join the two
halves — they are **anatomically contiguous** and **not
functionally lateralized** in the way the cerebral
hemispheres are. The **only laterality facts** are the
**per-tract crossing patterns**.

Iterating the white matter's structural children (recommended
consumer pattern — verify against the tree)::

    WHITE_MATTER_CHILDREN = (
        "left",
        "right",
    )
    # The white matter is a CONTAINER with left and right
    # structural children — parallel to gray_matter.
    #
    # The funiculi (dorsal, lateral, ventral) and the named
    # tracts are PROSE at the container level, and
    # PROSPECTIVE STRUCTURAL CHILDREN of each left / right
    # module (once those are wired).

Reaching the gray matter (recommended consumer pattern — the
SIBLING tissue type)::

    # The gray matter is the INNER tissue of the cord —
    # neuronal cell bodies in the horns and laminae:
    #
    #   spinal_cord.gray_matter
    #
    # The white matter is the OUTER tissue; the gray matter is
    # the INNER. The two are SIBLINGS under spinal_cord.

Reaching the left and right white matter (recommended
consumer pattern — the structural children)::

    # The left and right white matter are the two halves —
    # joined by the anterior and posterior white commissures:
    #
    #   spinal_cord.white_matter.left
    #   spinal_cord.white_matter.right
    #
    # The two halves are MIDLINE-CONTIGUOUS (not fully
    # independent) through the commissures.

Reaching the central canal (recommended consumer pattern — if
wired as a separate structure)::

    # The central canal is the CSF-filled ependymal-lined
    # space at the CENTER of the gray matter — the caudal
    # continuation of the ventricular system:
    #
    #   spinal_cord.central_canal
    #
    # Verify against the tree — the canal may be wired as a
    # separate structure or documented as PROSE within the
    # gray_matter modules.

Reaching the spinal nerves (recommended consumer pattern —
the PNS interface)::

    # The spinal nerves (31 pairs) are PNS structures that
    # emerge from the cord via the dorsal and ventral roots —
    # the dorsal root enters the dorsal horn (gray matter)
    # and the dorsal column (white matter), and the ventral
    # root exits the ventral horn (gray matter):
    #
    #   peripheral_nervous_system.spinal_nerves
    #
    # The white matter is CNS; the spinal nerves are PNS. The
    # dorsal and ventral rootlets are the transition zone.

Reaching the DRGs (recommended consumer pattern — the PNS
sensory ganglia)::

    # The dorsal root ganglia (DRGs) contain the primary
    # sensory neuron cell bodies whose central axons ENTER
    # the dorsal horn (gray matter) and the dorsal column
    # (white matter):
    #
    #   peripheral_nervous_system.dorsal_root_ganglia
    #
    # The DRG is PNS; the dorsal horn and dorsal column are
    # CNS.

Reaching the SLEA components (recommended consumer pattern —
NOTE the white matter is NOT included)::

    # The SLEA continuum includes the central nucleus (in the
    # amygdala) and the BNST, ventral pallidum, and nucleus
    # accumbens (wired elsewhere). It does NOT include the
    # spinal cord white matter:
    #
    #   ...medial_temporal_lobe.amygdala.central_nucleus
    #   ...extended_amygdala.stria_terminalis.bed_nucleus_of_stria_terminalis
    #   ...basal_ganglia.globus_pallidus.ventral_pallidum
    #   ...basal_ganglia.striatum.ventral_striatum.nucleus_accumbens
    #
    # The white matter is SLEA-FREE.

Funiculus / tract detail (not wired at the container level —
consult references or the left / right modules)::

    # The white matter's funiculi and tracts are PROSE at
    # this container level, and PROSPECTIVE STRUCTURAL
    # CHILDREN of each left / right module:
    #   dorsal funiculus   -> dorsal columns (fasciculus
    #                         gracilis + cuneatus)
    #   lateral funiculus  -> lateral corticospinal,
    #                         spinothalamic, rubrospinal,
    #                         dorsal + ventral spinocerebellar,
    #                         spinoreticular, spinomesencephalic
    #   ventral funiculus  -> anterior corticospinal,
    #                         ventral spinothalamic,
    #                         vestibulospinal, reticulospinal,
    #                         tectospinal
    #   anterior white commissure -> spinothalamic +
    #                                anterior corticospinal
    #                                crossing
    #   posterior white commissure -> small crossing ventral
    #                                  to the dorsal columns
    #
    # Do not attempt to resolve these as sub-paths of the
    # white_matter container unless the tree explicitly wires
    # them (they belong to the left / right modules).

Regional volume gradient (not wired — consult references)::

    # The white-matter volume varies regionally — LARGEST at
    # the cervical level, SMALLEST at the sacral level
    # (ascending tracts accumulate as you go rostrally):
    #   cervical  -> largest (all tracts from below)
    #   thoracic  -> intermediate
    #   lumbar    -> smaller (fewer ascending from below)
    #   sacral    -> smallest (only tracts terminating /
    #                originating at sacral cord)
    #
    # Do not attempt to resolve these as sub-paths.

Bilateral iteration (recommended consumer pattern)::

    for side in ("left", "right"):
        wm_path = f"spinal_cord.white_matter.{side}"
        # resolve wm_path through the memory/recall layer
        # NOTE: left and right are MIDLINE-CONTIGUOUS through
        # the anterior and posterior white commissures — not
        # fully independent halves.

References
----------
*   **Spinal cord anatomy — the definitive text / atlas:**
    Watson, C., Paxinos, G., Kayalioglu, G. (2009). *The
    Spinal Cord: A Christopher and Dana Reeve Foundation
    Text and Atlas*. Elsevier. (The standard reference for
    funiculi, tracts, and the white-matter organization of
    the spinal cord.)
*   **Spinal cord — Gray's Anatomy:** Standring, S. (2020).
    *Gray's Anatomy: The Anatomical Basis of Clinical
    Practice*, 42nd ed. Elsevier.
*   **Standard spinal cord neuroanatomy:** Brodal, A.
    (2010). *The Central Nervous System: Structure and
    Function*, 4th ed. (Spinal cord white matter — funiculi
    and tracts — in overview.)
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
    *Magnetic Resonance of Myelination and Myelin Disorders*,
    3rd ed. Springer.
*   **HIV vacuolar myelopathy:** Petito, C.K., Navia, B.A.,
    Cho, E.S., Jordan, B.D., George, D.C., Price, R.W.
    (1985). "Vacuolar myelopathy pathologically resembling
    subacute combined degeneration in patients with the
    acquired immunodeficiency syndrome." *New England
    Journal of Medicine* 312:874–879.
*   **Nitrous oxide and B12/copper — the toxic subacute
    combined degeneration:** Weimann, J. (2003). "Toxicity
    of nitrous oxide." *Best Practice & Research Clinical
    Anaesthesiology* 17:47–61.
*   **Corticospinal tract — the descending motor pathway:**
    Lemon, R.N. (2008). "Descending pathways in motor
    control." *Annual Review of Neuroscience* 31:195–218.
*   **Spinothalamic tract — the ascending pain pathway:**
    Willis, W.D., Zhang, X., Honda, C.N., Giesler, G.J.
    (2001). "A critical review of the role of the proposed
    VMpo nucleus in pain." *Journal of Pain* 2:79–94.
*   **Dorsal column-medial lemniscus pathway:**
    Kaas, J.H. (2004). "The somatosensory system." In:
    *The Human Nervous System* (Paxinos, G., Mai, J.K.,
    eds.). (The dorsal column-medial lemniscus pathway —
    the ascending fine touch / vibration / proprioception
    system.)
*   **Propriospinal fibers:** Bareyre, F.M., Kerschensteiner,
    M., Raineteau, O., Mettenleiter, T.C., Weinmann, O.,
    Schwab, M.E. (2004). "The injured spinal cord
    spontaneously forms a new intraspinal circuit in adult
    rats." *Nature Neuroscience* 7:269–277. (Propriospinal
    fibers — the intersegmental coordination substrate.)
*   **SLEA (contrast — the white matter is not included):**
    Alheid, G.F., Heimer, L. (1988). "New perspectives in
    basal forebrain organization of special relevance for
    neuropsychiatric disorders." *Neuroscience* 27:1–39.
    (SLEA continuum — BNST, central nucleus, ventral
    pallidum, nucleus accumbens; NOT the spinal cord white
    matter.)
*   NeuroNames — White matter of spinal cord; FMA — White
    matter of spinal cord.
"""