# -*- coding: utf-8 -*-
import os
import sys

# Import builder
from generate_all_subject_pdfs import build_subject_pdf

meoc_data = [
    {
        "unit_title": "UNIT - I: MICROWAVE TUBES (O-TYPE: KLYSTRONS & TWT)",
        "syllabus": "Limitations of conventional tubes, O-type vs M-type, Two-Cavity Klystron (Applegate diagram, velocity modulation, bunching), Reflex Klystron (modes, repeller, power/efficiency), Helix TWT (Slow wave structures, amplification, suppression of oscillations).",
        "two_markers": [
            {
                "q": "Why do conventional vacuum tubes fail to operate effectively at microwave frequencies?",
                "ans": "Conventional tubes fail at microwave frequencies (&gt;1 GHz) primarily due to: (1) <b>Transit Time Effect:</b> When the electron transit time between cathode and plate becomes comparable to the RF signal period, electrons experience both accelerating and decelerating phases, leading to severe dielectric loading and phase distortion. (2) <b>Lead Inductance and Inter-electrode Capacitance (LC resonance):</b> Stray reactance drastically lowers the resonant frequency and reduces input impedance. (3) <b>Radiation and Skin Effect Losses:</b> RF power radiates from wire leads, and current concentrates on conductor surfaces, causing excessive ohmic dissipation."
            },
            {
                "q": "Differentiate between O-type and M-type microwave tubes with examples.",
                "ans": "In <b>O-type tubes</b> (Linear Beam, e.g., Two-Cavity Klystron, Reflex Klystron, TWT), the DC accelerating electric field and the static magnetic focusing field are parallel to each other along the longitudinal axis of electron motion. In <b>M-type tubes</b> (Cross-Field, e.g., Magnetron), the static magnetic field is perpendicular (crossed) to the applied DC electric field, forcing electrons into cycloidal orbital trajectories where potential energy converts directly into RF energy."
            },
            {
                "q": "What is the primary function of a Slow Wave Structure (SWS) in a Traveling Wave Tube (TWT)?",
                "ans": "Electrons in a vacuum travel at speeds typically around 0.1c to 0.2c (where c is the speed of light), whereas electromagnetic waves propagate in free space or conventional waveguides at phase velocities equal to or exceeding c. A helical Slow Wave Structure acts as a non-resonant delay line, forcing the RF wave to propagate along the helical wire pitch, thereby reducing its axial phase velocity ($v_p \\approx c \\cdot \\sin\\psi$) to match the electron beam velocity ($v_e$), establishing sustained continuous beam-wave energy transfer."
            },
            {
                "q": "Define the electronic admittance of a Reflex Klystron and state the condition for sustained oscillations.",
                "ans": "Electronic admittance ($Y_e = G_e + jB_e$) represents the ratio of the induced RF bunching current to the RF gap voltage in the klystron cavity. Sustained microwave oscillations occur when the total loop admittance is zero: $Y_e + Y_{cavity} = 0$, requiring the electronic conductance to be negative ($G_e &lt; 0$) and its magnitude to exceed or equal the cavity shunt conductance ($|-G_e| \\ge G_L$) with zero net phase angle."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the principle of Velocity Modulation and Bunching process in a Two-Cavity Klystron Amplifier with the help of an Applegate Diagram.",
                "sections": [
                    {
                        "heading": "Basic Working Principle",
                        "text": "A Two-Cavity Klystron relies on kinetic velocity modulation followed by spatial current bunching. A steady electron beam emitted by an electron gun enters the first re-entrant cavity (Buncher Cavity), across which a small RF input voltage $V_1\\sin(\\omega t)$ exists. As electrons cross the buncher grid gap, their velocities are altered based on the instant of arrival relative to the RF cycle.",
                        "diagram": """   Electron Gun       Buncher Cavity (RF Input)     Drift Space          Catcher Cavity (RF Output)     Collector
     [Cathode] =====> [Grid A | Grid B] ============> [Electron Bunches] => [Grid C | Grid D] ========> [Anode]
                         ~ RF In (V1 sin wt)                                      ~ High RF Out (V2)"""
                    },
                    {
                        "heading": "Velocity Modulation Mechanism",
                        "text": "1. <i>Early Electrons ($t_a$):</i> Enter during the negative half-cycle; opposing electric field decelerates them to velocity $v_{min} &lt; v_0$.<br/>2. <i>Reference Electrons ($t_b$):</i> Enter at the zero-crossing RF voltage; pass completely unaffected with undisturbed nominal DC velocity $v_0 = \\sqrt{2e V_0 / m}$.<br/>3. <i>Late Electrons ($t_c$):</i> Enter during the positive half-cycle; aiding electric field accelerates them to $v_{max} &gt; v_0$."
                    },
                    {
                        "heading": "Applegate Diagram & Formation of Bunches",
                        "text": "In the field-free drift space, the faster (late) electrons overtake the reference electrons, while the slower (early) electrons lag behind. At a specific axial distance known as the bunching distance ($L$), all three trajectory paths intersect, coalescing into concentrated packets or 'bunches' of charge.",
                        "diagram": """Distance (z) ^
             |                  / (Faster electron from positive RF half-cycle)
             |                 /
     Catcher |===============( BUNCH FORMED: Maximum RF Induced Current )================
             |               / | \\
             |              /  |  \\
     Buncher |-------------/---|---\\----------------------------------------------------
             |            ta   tb   tc   (Time of entry into buncher gap) --->"""
                    },
                    {
                        "heading": "RF Power Extraction & Efficiency",
                        "text": "The bunched beam traverses the second cavity (Catcher Cavity) tuned to the input frequency. The bunches arrive during retarding RF half-cycles across the catcher gap, decelerating the electrons and transferring kinetic beam power to the cavity electromagnetic field. The theoretical maximum electronic efficiency of a two-cavity klystron is <b>58.2%</b> (given by $J_1(X)_{max} \\approx 0.582$)."
                    }
                ]
            },
            {
                "q": "Describe the construction, mode characteristics, and Applegate diagram of a Reflex Klystron Oscillator.",
                "sections": [
                    {
                        "heading": "Constructional Details",
                        "text": "Unlike the multi-cavity klystron, the Reflex Klystron utilizes only a <b>single re-entrant resonant cavity</b> that serves simultaneously as both buncher and catcher. An electron gun fires an electron beam through the cavity grids towards a negatively biased Repeller electrode placed at potential $-V_r$ relative to the cathode.",
                        "diagram": """   Cathode (-V0)       Cavity Anode (+Grounded)       Repeller Electrode (-Vr)
      [====] -----------> [Grid 1 | Grid 2] -----------> [  REPELLER PLATE  ]
                           (Resonant Cavity)              (Negative Potential)
                                 |  ^
                           [RF Output Loop]"""
                    },
                    {
                        "heading": "Reflex Mechanism & Applegate Diagram",
                        "text": "1. Electrons pass through the cavity and undergo velocity modulation.<br/>2. After leaving the cavity, electrons enter the retarding electric field created by the repeller plate.<br/>3. The electrons decelerate, stop, reverse direction, and are reflected back through the same cavity.<br/>4. Faster electrons penetrate deeper into the repeller space, taking longer round-trip times; slower electrons penetrate less and return faster. Consequently, electrons group into bunches centered on the retarding reference electron.",
                        "diagram": """Repeller |                      /\\
   Space |                     /  \\
         |                    /    \\    (Faster electron: deeper penetration, longer time)
         |                   /  /\\  \\   (Reference electron: optimum transit time)
         |                  /  /  \\  \\  (Slower electron: shallow penetration, short time)
  Cavity |-----------------/--/----\\--\\-------------------------------------------------
         |                ta  tb    tc     Bunch returns in retarding phase: T = (n + 3/4)To"""
                    },
                    {
                        "heading": "Transit Time & Oscillating Modes",
                        "text": "For sustained oscillation, bunches must return when the cavity RF voltage is at its maximum retarding value. This requires the total repeller drift transit time to satisfy the mode relationship: <b>$T = \\left(n + \\frac{3}{4}\\right) T_0$</b>, where $n = 1, 2, 3...$ corresponds to oscillation modes $1\\frac{3}{4}, 2\\frac{3}{4}, 3\\frac{3}{4}$. The $2\\frac{3}{4}$ mode typically offers the optimum trade-off between power output and electronic tuning range."
                    }
                ]
            },
            {
                "q": "With neat structural diagrams, explain the amplification mechanism and suppression of oscillations in a Helix Traveling Wave Tube (TWT).",
                "sections": [
                    {
                        "heading": "Construction & Components",
                        "text": "A Traveling Wave Tube (TWT) is a non-resonant broadband microwave amplifier. Its major structural elements include: (1) <b>Electron Gun:</b> Emits a high-density cylindrical electron beam. (2) <b>Helix Slow Wave Structure:</b> A wire coil delaying the electromagnetic wave. (3) <b>Permanent Magnetic Focusing Solenoid:</b> Confines the beam against space-charge divergence. (4) <b>Aquadag Attenuator:</b> Suppresses backward reflected waves. (5) <b>Collector:</b> Dissipates remnant beam energy.",
                        "diagram": """Electron Gun      RF Input        Helix Slow-Wave Structure        RF Output       Collector
  [Cathode] --->  (SWS In) ~~~ [=========================] ~~~> (SWS Out) ======> [ Anode ]
                                 |=== Attenuator ===|
                                 <-- Axial Magnetic Field B0 -->"""
                    },
                    {
                        "heading": "Continuous Wave-Beam Interaction",
                        "text": "The RF input signal propagates around the helical turns at speed $c$, while advancing along the tube axis at velocity $v_p = c \\cdot \\sin\\psi$ (where $\\psi$ is the helix pitch angle). The electron beam is accelerated to an axial velocity $v_e$ slightly greater than $v_p$ ($v_e &gt; v_p$). The axial electric field continuously bunches electrons in decelerating phases, systematically transferring DC kinetic energy to the RF wave, causing exponential field amplification along the helix length.",
                        "diagram": """Wave Amplitude
      ^
      |                                      /-- High Gain Amplified Output
      |                          Attenuator /
      |                        [Loss Region]
      |               /-----------/
      |  Input ~~~~~~/
      +----------------------------------------------------> Axial Distance (z)"""
                    },
                    {
                        "heading": "Suppression of Backward Oscillations",
                        "text": "Impedance mismatches at the output RF coupler create backward-propagating reflected waves. If reflected waves reach the input in phase, spurious self-oscillations destroy amplifier stability. A carbon-based lossy coating (<b>Aquadag Attenuator</b>) is coated near the center of the helix. It completely absorbs backward reflected waves while allowing the tightly bunched electron beam to pass unharmed, re-inducing the amplified RF wave on the downstream helix section."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - II: M-TYPE TUBES & MICROWAVE SOLID-STATE DEVICES",
        "syllabus": "Cross-field effects, Cylindrical Magnetron (Hull cut-off and Hartree threshold conditions, Pi-mode operation, Strapping), Solid-state devices (Gunn Diode, RWH Theory, Gunn modes, IMPATT and TRAPATT operational principles).",
        "two_markers": [
            {
                "q": "State the Hull Cut-off condition in a cylindrical magnetron.",
                "ans": "The Hull Cut-off magnetic equation defines the critical magnetic flux density ($B_c$) required to prevent electrons emitted from the cathode from reaching the coaxial anode under a fixed DC anode voltage $V_0$: <b>$B_c = \\frac{1}{d}\\sqrt{\\frac{8 m V_0}{e}} \\cdot \\left[\\frac{r_a}{r_a^2 - r_c^2}\\right]$</b>. If $B &gt; B_c$, electrons are curved back before grazing the anode, creating an electron rotating cloud essential for RF oscillation."
            },
            {
                "q": "Why is 'Strapping' employed in cavity magnetrons?",
                "ans": "An 8-cavity magnetron has multiple resonant modes with very close resonant frequencies, making mode jumping likely during operation. <b>Strapping</b> involves connecting alternate anode poles with heavy copper rings to lock the phase difference between adjacent cavities strictly to $\\pi$ radians ($180^\\circ$), isolating the desired $\\pi$-mode frequency from unwanted neighboring degenerate modes."
            },
            {
                "q": "Explain the Ridley-Watkins-Hilsum (RWH) transferred-electron mechanism in a Gunn Diode.",
                "ans": "Gunn diodes fabricated from III-V semiconductors (e.g., n-type GaAs, InP) possess a two-valley conduction band. Under high electric fields exceeding threshold ($E_{th} \\approx 3.2\\text{ kV/cm}$), conduction electrons transfer from the high-mobility lower energy valley ($\Gamma$) to the low-mobility higher energy satellite valley ($L$). This transfer causes carrier velocity to drop as electric field increases, producing <b>Negative Differential Resistance (NDR)</b>."
            },
            {
                "q": "Compare IMPATT and TRAPATT diodes in terms of operating principle and efficiency.",
                "ans": "<b>IMPATT (Impact Ionization Avalanche Transit Time):</b> Relies on reverse avalanche impact ionization multiplication combined with carrier transit-time delay; exhibits typical DC-to-RF conversion efficiency of <b>10% to 15%</b> at frequencies above 30 GHz.<br/><b>TRAPATT (Trapped Plasma Avalanche Triggered Transit):</b> Employs an avalanche shock-front creating a dense electron-hole trapped plasma that temporarily collapses internal electric field; operates at lower microwave frequencies (&lt;10 GHz) with exceptionally high efficiencies of <b>50% to 75%</b>."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the operation of a Cylindrical Cavity Magnetron in $\\pi$-Mode, including the concept of the electron wheel (spokes).",
                "sections": [
                    {
                        "heading": "Cross-Field Geometry & Working Principle",
                        "text": "A cavity magnetron is a crossed-field (M-type) microwave oscillator. The central cylindrical cathode is surrounded by a coaxial copper anode block containing evenly spaced resonant cavities. A radial DC electric field ($E_r$) and an axial static magnetic field ($B_z$) are mutually perpendicular in the anode-cathode interaction space.",
                        "diagram": """                +---------------- Anode Block (+V0) ----------------+
                |     ___       ___       ___       ___       ___     |
                |    /   \\     /   \\     /   \\     /   \\     /   \\    |  <-- Cavity Resonators
                |   |     |   |     |   |     |   |     |   |     |   |
                |    \\___/     \\___/     \\___/     \\___/     \\___/    |
                |      |         |         |         |         |      |  <-- Anode Vanes (+ - + -)
                |                                                     |
                |                 [ Rotating Spoke ]                  |  <-- Cross Field (E x B)
                |                        o o o                        |
                |                     ( Cathode )                     |  <-- Central Cathode (-ve)
                +-----------------------------------------------------+"""
                    },
                    {
                        "heading": "Pi-Mode ($\\pi$-Mode) Phase Relationship",
                        "text": "In $\\pi$-mode operation, the RF phase difference between adjacent anode cavity segments is precisely $\\pi$ radians ($180^\\circ$). This means alternate vanes maintain opposite RF polarities at any given instant ($+,-,+,-$). As the RF field oscillates at cavity resonance, electric fields fringe across each cavity gap into the interaction space."
                    },
                    {
                        "heading": "Trajectory of Electrons & Formation of Spokes",
                        "text": "Electrons follow epicycloidal trajectories governed by the Lorentz drift velocity $v_d = \\vec{E} \\times \\vec{B} / B^2$.<br/>1. <i>Favorable (Phase-retarded) Electrons:</i> Emitted in regions where the tangential RF electric field opposes their drift; these electrons transfer potential energy to the RF field, lose orbital velocity, and drift outward toward the anode.<br/>2. <i>Unfavorable (Accelerated) Electrons:</i> Absorb energy from the RF field; their orbit radii decrease and they turn back into the cathode, dissipating energy as heat ('back-heating').<br/>The surviving favorable electrons bundle into synchronous <b>rotating charge spokes</b> (resembling a rotating wheel), delivering continuous energy to all cavities."
                    },
                    {
                        "heading": "Hartree and Hull Operating Boundaries",
                        "text": "Stable oscillations occur between two boundary conditions: (1) <b>Hull Cut-off Voltage ($V_c$):</b> Minimum anode voltage below which electrons cannot strike the anode without RF interaction. (2) <b>Hartree Threshold Voltage ($V_h$):</b> Threshold voltage necessary for electron drift velocity to match the phase velocity of the traveling RF electromagnetic wave ($v_d = v_{phase}$)."
                    }
                ]
            },
            {
                "q": "Explain the Gunn Effect and describe the Gunn Diode characteristics and modes of operation based on RWH Theory.",
                "sections": [
                    {
                        "heading": "Two-Valley Conduction Band Model (RWH Theory)",
                        "text": "The Gunn diode is a bulk negative-resistance semiconductor device with no p-n junction. Fabricated from n-type Gallium Arsenide (GaAs), its conduction band features two valleys separated by an energy gap $\\Delta E = 0.36\\text{ eV}$:<br/>1. <b>Lower Central Valley ($\Gamma$):</b> High electron mobility ($\\mu_1 \\approx 8000\\text{ cm}^2/\\text{V}\\cdot\\text{s}$), low effective mass ($m^*_1 = 0.067 m_0$).<br/>2. <b>Upper Satellite Valley ($L$):</b> Low electron mobility ($\\mu_2 \\approx 180\\text{ cm}^2/\\text{V}\\cdot\\text{s}$), high effective mass ($m^*_2 = 1.2 m_0$).",
                        "diagram": """   Energy (E) ^
              |         Upper Satellite Valley (L) [Low mobility: 180 cm2/Vs]
              |               \\_____/
              |                  ^
              |                  |  Delta E = 0.36 eV (Electron transfer occurs when E > 3.2 kV/cm)
              |         \\_____/  v
              |     Lower Valley (Gamma) [High mobility: 8000 cm2/Vs]
              +----------------------------------------------------> Momentum (k)"""
                    },
                    {
                        "heading": "V-I & Drift Velocity Characteristics",
                        "text": "When the bias electric field exceeds the critical threshold ($E_{th} \\approx 3.2\\text{ kV/cm}$), thermalized electrons gain sufficient energy to scatter into the upper satellite valley. The overall average electron drift velocity drops with further increases in electric field, resulting in a region of <b>Negative Differential Resistivity (NDR)</b>: $dv/dE &lt; 0$.",
                        "diagram": """Drift Velocity (v)
       ^         Peak (v_peak ~ 2.2 x 10^7 cm/s)
       |           /\\
       |          /  \\
       |         /    \\  <--- Negative Differential Mobility Region (dv/dE < 0)
       |        /      \\_______ Saturation Velocity (v_sat ~ 10^7 cm/s)
       +-------+-------+-----------------------------> Electric Field (E)
               0      Eth (3.2 kV/cm)"""
                    },
                    {
                        "heading": "Modes of Operation",
                        "text": "1. <b>Gunn Domain Mode:</b> High-field dipole domains nucleate at the cathode, travel across length $L$ at velocity $v_d$, and collapse at the anode. Oscillation frequency $f = v_d / L$.<br/>2. <b>LSA (Limited Space-charge Accumulation) Mode:</b> An external high-frequency RF cavity swings the total field below $E_{th}$ each cycle before dipole domains can form, yielding maximum RF output power and efficiencies up to 20% at millimetric frequencies.<br/>3. <b>Quenched & Delayed Domain Modes:</b> External cavity tuning quenches domains prematurely or delays domain nucleation."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - III: WAVEGUIDE COMPONENTS & MULTIPORT JUNCTIONS",
        "syllabus": "Coupling mechanisms (probe, loop, aperture), Waveguide discontinuities (windows, screws, matched loads), Attenuators (resistive card, rotary vane), Phase shifters (dielectric, rotary vane), Multiport junctions (E-plane, H-plane, Magic Tee), Ferrite components (Gyrator, Isolator, Circulator).",
        "two_markers": [
            {
                "q": "What is the difference between an E-plane Tee and an H-plane Tee junction?",
                "ans": "An <b>E-plane Tee</b> (Series Tee) has its side arm aligned parallel to the Electric field ($E$) of the main waveguide; signals entering the side arm divide into the collinear arms with <b>equal magnitude but $180^\\circ$ out of phase</b> ($S_{13} = -S_{23}$). An <b>H-plane Tee</b> (Shunt Tee) has its side arm aligned parallel to the Magnetic field ($H$); signals entering the side arm divide into the collinear arms with <b>equal magnitude and identical phase</b> ($S_{13} = S_{23}$)."
            },
            {
                "q": "State the non-reciprocal property of Ferrites in microwave components.",
                "ans": "Ferrites are ceramic ferromagnetic materials with high resistivity and non-unity tensor permeability under a static DC magnetic bias. Because precession of magnetic dipoles has a unique rotational sense, electromagnetic waves experience <b>Faraday rotation</b> (non-reciprocal phase shift and polarization rotation), allowing forward wave transmission while blocking or absorbing reverse reflections."
            },
            {
                "q": "Define the Scattering Matrix ([S]-matrix) and state why Z or Y parameters are unsuitable at microwave frequencies.",
                "ans": "The [S]-matrix relates incident normalized voltage waves ($a_n$) to reflected voltage waves ($b_n$) at each device port: $[b] = [S][a]$. Standard impedance ($Z$) or admittance ($Y$) matrices require terminal short-circuit and open-circuit measurements, which are practically impossible at microwave frequencies due to lead inductance, stray capacitance, parasitic radiation, and high breakdown risks."
            },
            {
                "q": "Mention the function of an Isolator in a microwave signal generator bench.",
                "ans": "An <b>Isolator</b> is a non-reciprocal two-port ferrite transmission device that permits microwave power to flow from the microwave source (klystron/Gunn) to the load with negligible insertion loss (&lt;0.5 dB), but completely absorbs power reflected back from downstream mismatches (isolation &gt;25 dB), protecting the generator from frequency pulling and thermal damage."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the construction, operation, and Scattering Matrix derivation of a Magic Tee (Hybrid Tee) junction.",
                "sections": [
                    {
                        "heading": "Structure and Configuration",
                        "text": "A Magic Tee is a 4-port waveguide junction created by integrating an E-plane arm (Port 4) and an H-plane arm (Port 3) onto a standard collinear waveguide section (Ports 1 and 2). It combines the characteristics of both series and shunt tees.",
                        "diagram": """                               Port 4 (E-arm / Difference Port Delta)
                                              | |
                                              | |
                                       +------+ +------+
             Port 1 (Collinear) <======|    Junction   |======> Port 2 (Collinear)
                                       +------+ +------+
                                              / /
                                             / /
                                   Port 3 (H-arm / Sum Port Sigma)"""
                    },
                    {
                        "heading": "Operational Properties",
                        "text": "1. <b>Input at H-Arm (Port 3):</b> Energy divides equally in-phase between Port 1 and Port 2 ($E_1 = E_2$), with zero coupling to Port 4 ($S_{43} = 0$).<br/>2. <b>Input at E-Arm (Port 4):</b> Energy divides equally with $180^\\circ$ phase opposition between Port 1 and Port 2 ($E_1 = -E_2$), with zero coupling to Port 3 ($S_{34} = 0$).<br/>3. <b>Simultaneous Input at Ports 1 & 2:</b> Port 3 produces the vector sum ($E_1 + E_2$), while Port 4 produces the vector difference ($E_1 - E_2$).<br/>4. <b>Isolation:</b> Port 3 and Port 4 are completely isolated from each other ($S_{34} = S_{43} = 0$)."
                    },
                    {
                        "heading": "Derivation of the S-Matrix",
                        "text": "For a matched Magic Tee with all ports terminated in matched loads ($S_{ii} = 0$):<br/>From E-plane symmetry: $S_{14} = -S_{24} = 1/\\sqrt{2}$<br/>From H-plane symmetry: $S_{13} = S_{23} = 1/\\sqrt{2}$<br/>Cross-isolation: $S_{34} = S_{43} = 0$<br/>Applying unitarity ($[S]^T [S]^* = [I]$):",
                        "diagram": """         [   0      0    1/sqrt(2)   1/sqrt(2)  ]
         [   0      0    1/sqrt(2)  -1/sqrt(2)  ]
   [S] = [ 1/sqrt(2) 1/sqrt(2)    0          0      ]
         [ 1/sqrt(2)-1/sqrt(2)    0          0      ]"""
                    },
                    {
                        "heading": "Practical Applications",
                        "text": "Magic Tees are widely used as: (1) Microwave balanced mixers in radar receivers, (2) Impedance measurement bridges, (3) Variable power dividers, and (4) Duplexers separating transmit and receive channels."
                    }
                ]
            },
            {
                "q": "Describe the construction and working principles of a Rotary Vane Attenuator and a Ferrite Isolator.",
                "sections": [
                    {
                        "heading": "Rotary Vane Attenuator",
                        "text": "A precision instrument designed to provide calibrated attenuation independent of frequency over the entire waveguide band. It consists of three coaxial cylindrical waveguide sections:<br/>1. <b>Input Transition:</b> Rectangular-to-circular transition with a fixed horizontal resistive card that absorbs vertical $E$-field components.<br/>2. <b>Rotatable Center Section:</b> Circular section housing a rotatable resistive card positioned at angle $\\theta$ relative to the vertical axis.<br/>3. <b>Output Transition:</b> Circular-to-rectangular transition with a fixed horizontal resistive card.",
                        "diagram": """   [Rectangular In] ----> [Circular Section with] ----> [Rectangular Out]
   [Horizontal Card]      [Center Rotatable Card]      [Horizontal Card]
                                (Angle theta)
   Total Attenuation = -40 * log10(cos(theta)) dB"""
                    },
                    {
                        "heading": "Mathematical Law of Attenuation",
                        "text": "An incident wave with field $E_i$ encounters the center card at angle $\\theta$. The component parallel to the card ($E_i\\sin\\theta$) is absorbed, and the orthogonal component ($E_i\\cos\\theta$) emerges. At the output card, only the vertical component reaches the output guide: $E_o = E_i\\cos^2\\theta$. Therefore, attenuation in decibels is strictly: <b>$\\alpha = -20\\log_{10}(\\cos^2\\theta) = -40\\log_{10}(\\cos\\theta)\\text{ dB}$</b>."
                    },
                    {
                        "heading": "Ferrite Isolator (Faraday-Rotation Type)",
                        "text": "A Ferrite Isolator allows unidirectional microwave transmission. It incorporates a central circular waveguide section containing a thin ferrite rod biased longitudinally by a permanent axial magnet, producing a non-reciprocal $45^\\circ$ polarization rotation.",
                        "diagram": """Forward:  [Vertical In] ---> [Rotates +45 deg] ---> [45-deg Flange] ---> Transmission (Loss < 0.5 dB)
Reverse:  [45-deg Load] <--- [Rotates +45 deg (now 90 deg)] <--- [Reflected Wave] -> Absorbed by Resistive Card!"""
                    },
                    {
                        "heading": "Forward vs. Backward Wave Action",
                        "text": "• <b>Forward Propagation:</b> Vertical input wave passes the input card unattenuated, is rotated $+45^\\circ$ by the ferrite, matches the $+45^\\circ$ aligned output flange, and exits freely.<br/>• <b>Reverse Propagation:</b> Reflected wave enters at $45^\\circ$, is rotated another non-reciprocal $+45^\\circ$ in the same rotational sense (reaching $90^\\circ$ total), making it parallel to the input horizontal resistive card where it is completely dissipated."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - IV: S-MATRIX, COUPLERS & MICROWAVE BENCH MEASUREMENTS",
        "syllabus": "Properties of [S] matrix, Directional Couplers (2-Hole, Bethe Hole, coupling factor, directivity), Microwave bench block diagram, Measurement of Attenuation, Frequency, VSWR (low and high double-minimum method), Cavity Q, Impedance.",
        "two_markers": [
            {
                "q": "Define Coupling Factor and Directivity of a Directional Coupler.",
                "ans": "<b>Coupling Factor ($C$):</b> A measure of the fraction of input power transferred to the coupled auxiliary arm: $C = 10\\log_{10}\\left(\\frac{P_i}{P_f}\\right)\\text{ dB}$.<br/><b>Directivity ($D$):</b> A measure of the coupler's ability to discriminate between forward and backward waves in the auxiliary guide: $D = 10\\log_{10}\\left(\\frac{P_f}{P_b}\\right)\\text{ dB}$ (where $P_i$ = Incident power, $P_f$ = Forward coupled power, $P_b$ = Back/reverse coupled power)."
            },
            {
                "q": "State the key mathematical properties of the Scattering Matrix for a lossless, reciprocal junction.",
                "ans": "1. <b>Symmetry (Reciprocity):</b> For any passive reciprocal junction containing isotropic media, $[S] = [S]^T$, meaning $S_{ij} = S_{ji}$.<br/>2. <b>Unitary Property (Conservation of Energy):</b> For a lossless junction, the sum of products of terms in any column with complex conjugates of another column is zero: $[S]^T [S]^* = [I]$, which requires $\\sum_{k=1}^N S_{ki} S_{ki}^* = 1$ and $\\sum_{k=1}^N S_{ki} S_{kj}^* = 0$ for $i \\neq j$."
            },
            {
                "q": "Explain why the Double Minimum Method is necessary for measuring high VSWR ($S &gt; 10$).",
                "ans": "For high VSWR ($S &gt; 10$), the standing wave voltage minimum ($V_{min}$) is extremely small, making the detector probe sensitive to noise, while at $V_{max}$ the high electric field forces the crystal detector out of its square-law calibration region into linear/saturation zones. The <b>Double Minimum Method</b> measures the physical distance between two points around $V_{min}$ where power doubles, circumventing $V_{max}$ measurements entirely."
            },
            {
                "q": "What is the function of the slotted line carriage in a microwave test bench?",
                "ans": "A slotted line consists of a precision waveguide section with a narrow longitudinal centerline slot where a tunable coaxial crystal probe penetrates slightly to sample the internal electric field distribution along the transmission line without disturbing electromagnetic field propagation."
            }
        ],
        "five_markers": [
            {
                "q": "Illustrate and explain the complete Microwave Test Bench setup with block diagram and detail the measurement of Frequency and Attenuation.",
                "sections": [
                    {
                        "heading": "Block Diagram of Standard Microwave Test Bench",
                        "text": "A standard laboratory microwave test bench consists of microwave source generation, signal conditioning, propagation monitoring, and power detection components configured in cascade.",
                        "diagram": """+-----------+     +----------+     +------------+     +-------------+     +-------------+     +----------+
| Microwave | --> | Ferrite  | --> | Variable   | --> | Frequency   | --> | Slotted     | --> | Load /   |
| Source    |     | Isolator |     | Attenuator |     | Wavemeter   |     | Line Section|     | Device   |
| (Klystron)|     +----------+     +------------+     +-------------+     +------+------+     | (DUT)    |
+-----------+                                                                    |        +----------+
                                                                            [ Tunable  ]
                                                                            [ Detector ] ===> [ VSWR Meter ]"""
                    },
                    {
                        "heading": "Functions of Individual Sub-Blocks",
                        "text": "1. <b>Microwave Source:</b> Reflex Klystron or Gunn Oscillator powered by a regulated power supply, square-wave modulated at 1 kHz.<br/>2. <b>Isolator:</b> Protects source from reflections and prevents frequency pulling.<br/>3. <b>Variable Attenuator:</b> Regulates signal power level and prevents detector saturation.<br/>4. <b>Frequency Meter (Cavity Wavemeter):</b> High-Q absorption cavity that absorbs signal power at resonance, producing a sharp dip on the VSWR meter to read guide frequency.<br/>5. <b>Slotted Section & Probe Carriage:</b> Detects standing wave patterns and voltage nodes.<br/>6. <b>VSWR Meter / Power Meter:</b> Narrowband 1 kHz tuned indicator displaying relative power in dB and standing wave ratios."
                    },
                    {
                        "heading": "Measurement of Frequency",
                        "text": "• <i>Direct Wavemeter Method:</i> Slowly tune the micrometer of the frequency cavity. At resonance, power absorbs and the meter needle drops sharply. Read calibrated resonance frequency $f_0$ directly.<br/>• <i>Slotted Line Method:</i> Terminate bench with a short circuit to establish high standing waves. Measure the physical distance between two adjacent minima ($d_1$ and $d_2$). The guide wavelength is $\\lambda_g = 2|d_1 - d_2|$. Frequency is: $f = c \\sqrt{(1/\\lambda_g)^2 + (1/\\lambda_c)^2}$ where $\\lambda_c = 2a$ for $TE_{10}$ mode."
                    },
                    {
                        "heading": "Measurement of Attenuation",
                        "text": "1. Connect bench directly to matched detector load; adjust attenuator to establish reference reading $P_1\\text{ (dB)}$ on meter.<br/>2. Insert device-under-test (DUT attenuator) between slotted line and load.<br/>3. Read attenuated output power level $P_2\\text{ (dB)}$.<br/>4. Insertion Loss / Attenuation is calculated as: <b>$\\alpha = P_1 - P_2\\text{ dB}$</b>."
                    }
                ]
            },
            {
                "q": "Describe the construction and working principle of a Two-Hole Directional Coupler and derive expressions for its coupling and directivity.",
                "sections": [
                    {
                        "heading": "Constructional Geometry",
                        "text": "A Two-Hole Directional Coupler consists of two parallel waveguides (Primary and Secondary) coupled via two small identical apertures spaced by an odd multiple of quarter-guide-wavelengths: <b>$d = (2n + 1)\\frac{\\lambda_g}{4}$</b> (typically $d = \\lambda_g / 4$).",
                        "diagram": """                     Port 1 (Input) ==============================> Port 2 (Transmitted)
                                           | Hole 1 |      | Hole 2 |
                                           +--------+      +--------+
                                           |<---- d = lambda_g / 4 ->|
                     Port 3 (Isolated) <============================= Port 4 (Coupled Forward)"""
                    },
                    {
                        "heading": "Operational Phase Cancellation Mechanism",
                        "text": "Assume an incident wave traveling from Port 1 to Port 2 with amplitude $A$:<br/>• <b>Forward Coupling toward Port 4:</b> Wave traveling through Hole 1 traverses distance $(d + d) = 2d$ in primary and secondary paths combined, while wave through Hole 2 traverses identical total length. Both contributions arrive at Port 4 <b>in-phase</b> and reinforce each other constructively: $E_4 = C_1 + C_2$.<br/>• <b>Backward Coupling toward Port 3:</b> The wave entering Hole 2 travels an extra round-trip distance $2d = 2(\\lambda_g/4) = \\lambda_g/2$, corresponding to an exact phase shift of $180^\\circ$ ($\\pi$ radians) relative to the wave through Hole 1. The two backward components cancel completely: $E_3 = C_1 + C_2 e^{-j\\pi} = C_1 - C_2 = 0$."
                    },
                    {
                        "heading": "Coupler Performance Formulations",
                        "text": "• <b>Coupling Factor:</b> $C = 10\\log_{10}(P_1 / P_4)\\text{ dB}$ (typically 3 dB, 10 dB, or 20 dB)<br/>• <b>Directivity:</b> $D = 10\\log_{10}(P_4 / P_3)\\text{ dB}$ (ideally $\\infty$, practically &gt;30 dB)<br/>• <b>Isolation:</b> $I = 10\\log_{10}(P_1 / P_3) = C + D\\text{ dB}$."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - V: OPTICAL FIBER TRANSMISSION MEDIA & SYSTEM DESIGN",
        "syllabus": "Optical fiber types, Light propagation (TIR, Acceptance angle, NA), Configurations (Step-Index, Graded-Index, Single/Multimode), Losses (Attenuation, Absorption, Scattering, Dispersion), Sources (LED, LASER, VCSEL), Detectors (PIN, APD), WDM, Link budget.",
        "two_markers": [
            {
                "q": "Define Numerical Aperture (NA) and Acceptance Angle of an optical fiber.",
                "ans": "<b>Acceptance Angle ($\\theta_a$):</b> The maximum angle of incidence at the fiber core face at which light is guided along the core by Total Internal Reflection: $\\theta_a = \\sin^{-1}\\left(\\sqrt{n_1^2 - n_2^2}\\right)$.<br/><b>Numerical Aperture (NA):</b> A dimensionless figure of merit measuring the light-gathering capability of the fiber: <b>$\\text{NA} = \\sin\\theta_a = \\sqrt{n_1^2 - n_2^2} \\approx n_1\\sqrt{2\\Delta}$</b> (where $n_1, n_2$ are core and cladding refractive indices)."
            },
            {
                "q": "Differentiate between Step-Index and Graded-Index optical fibers.",
                "ans": "In <b>Step-Index fibers</b>, the core refractive index is uniform throughout and drops sharply at the cladding boundary; light rays propagate along straight zig-zag paths, causing high intermodal dispersion in multimode versions. In <b>Graded-Index (GRIN) fibers</b>, the refractive index decreases parabolically from the center axis outwards to the cladding ($n(r) = n_1[1 - 2\\Delta(r/a)^g]^{1/2}$); light rays follow smooth sinusoidal curves where outer higher-speed rays catch up with axial rays, dramatically reducing intermodal dispersion."
            },
            {
                "q": "Distinguish between PIN Photodiode and Avalanche Photodiode (APD).",
                "ans": "A <b>PIN photodiode</b> consists of an intrinsic semiconductor layer sandwiched between P and N regions; it operates without internal gain (quantum efficiency $\\eta &lt; 1$, responsivity $\\sim 0.6 - 0.9\\text{ A/W}$), has lower noise, and requires low reverse bias (5-15 V). An <b>Avalanche Photodiode (APD)</b> operates under high reverse bias near breakdown to produce internal current gain ($M \\sim 50 - 300$) via impact ionization, providing significantly higher sensitivity at the cost of multiplication noise and temperature sensitivity."
            },
            {
                "q": "What is the primary objective of an Optical Power Link Budget?",
                "ans": "The Optical Power Link Budget calculates the maximum permissible transmission path loss to guarantee that sufficient optical power arrives at the photodetector to achieve the specified Bit Error Rate (BER): $P_{tx} - P_{rx\\text{-sens}} = \\alpha L + N_{splice} L_{splice} + N_{conn} L_{conn} + \\text{System Margin}$."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the light propagation mechanism in an optical fiber and derive the expressions for Acceptance Angle, Numerical Aperture, and Fractional Refractive Index.",
                "sections": [
                    {
                        "heading": "Total Internal Reflection & Ray Geometry",
                        "text": "An optical fiber is a cylindrical dielectric waveguide consisting of a core of refractive index $n_1$ surrounded by a cladding of slightly lower index $n_2$ ($n_1 &gt; n_2$). Light launched into the core from launching medium $n_0$ (air, $n_0 = 1.0$) propagates via consecutive Total Internal Reflections (TIR) provided the angle of incidence $\\phi$ at the core-cladding boundary exceeds the critical angle $\\phi_c = \\sin^{-1}(n_2 / n_1)$.",
                        "diagram": """           Cladding (n2)
    ---------------------------------------------------------
          /|                \\                 /
         / |                  \\             /
  Air   /  |                    \\         /       Core (n1 > n2)
 (n0)  /   |                      \\     /
----->* theta_a (Acceptance Angle)  \\ / (phi >= critical angle phi_c)
       \\   |                         ------------------------
        \\  |                        TIR Reflection Path
    ---------------------------------------------------------
           Cladding (n2)"""
                    },
                    {
                        "heading": "Mathematical Derivation",
                        "text": "Applying Snell's Law at the air-core entrance interface:<br/>$n_0 \\sin\\theta_a = n_1 \\sin\\theta_r = n_1 \\sin(90^\\circ - \\phi_c) = n_1 \\cos\\phi_c$<br/>Using trigonometric identity $\\cos\\phi_c = \\sqrt{1 - \\sin^2\\phi_c}$ and substituting critical angle $\\sin\\phi_c = n_2 / n_1$:<br/>$n_0 \\sin\\theta_a = n_1 \\sqrt{1 - \\left(\\frac{n_2}{n_1}\\right)^2} = \\sqrt{n_1^2 - n_2^2}$<br/>Assuming air launching medium ($n_0 = 1$):<br/><b>$\\text{Acceptance Angle: } \\theta_a = \\sin^{-1}\\left(\\sqrt{n_1^2 - n_2^2}\\right)$</b>"
                    },
                    {
                        "heading": "Numerical Aperture (NA) & Delta Relation",
                        "text": "The Numerical Aperture is defined as the sine of the acceptance angle:<br/><b>$\\text{NA} = \\sqrt{n_1^2 - n_2^2} = \\sqrt{(n_1 - n_2)(n_1 + n_2)}$</b><br/>Defining the Fractional Refractive Index Change $\\Delta = \\frac{n_1 - n_2}{n_1} \\implies n_1 - n_2 = n_1 \\Delta$. For weakly guiding fibers where $n_1 \\approx n_2$, $(n_1 + n_2) \\approx 2n_1$.<br/>Substituting: <b>$\\text{NA} \\approx n_1\\sqrt{2\\Delta}$</b>."
                    }
                ]
            },
            {
                "q": "Classify the various attenuation and dispersion mechanisms that occur in optical fiber communication links.",
                "sections": [
                    {
                        "heading": "Attenuation Mechanisms (Signal Loss)",
                        "text": "Attenuation measures the reduction of optical power as light travels through the fiber, expressed as $\\alpha = \\frac{10}{L}\\log_{10}\\left(\\frac{P_{in}}{P_{out}}\\right)\\text{ dB/km}$.",
                        "diagram": """Attenuation Loss Types:
  |-- 1. Material Absorption
  |     |-- Intrinsic (UV electronic absorption & IR vibrational lattice absorption)
  |     +-- Extrinsic (Transition metal ions Fe, Cu & OH- radical water peaks at 1383 nm)
  |-- 2. Radiative Scattering Losses
  |     |-- Rayleigh Scattering (Density fluctuations on sub-wavelength scale: Loss ~ 1 / lambda^4)
  |     +-- Mie Scattering (Structural inhomogeneities at core-cladding boundary)
  +-- 3. Geometric Bending Losses
        |-- Macrobending (Curvature radius larger than fiber diameter)
        +-- Microbending (Microscopic localized deviations along core axis)"""
                    },
                    {
                        "heading": "Dispersion Mechanisms (Pulse Broadening)",
                        "text": "Dispersion causes launched optical pulses to broaden in the time domain, producing Inter-Symbol Interference (ISI) and limiting total transmission bandwidth-distance capacity.",
                        "diagram": """Total Pulse Dispersion:
  |-- 1. Intermodal Dispersion (Multimode fibers only)
  |      Different ray paths (modes) traverse different physical lengths and arrive at different times:
  |      Delta_t_modal = (L * n1 / c) * Delta
  |-- 2. Intramodal / Chromatic Dispersion (Occurs in all fibers)
  |     |-- Material Dispersion (Refractive index n(lambda) varies non-linearly with source wavelength)
  |     +-- Waveguide Dispersion (Distribution of power between core and cladding varies with lambda)
  +-- 3. Polarization Mode Dispersion (PMD)
         Birefringence causes orthogonal polarization states (TE/TM) to travel at differing speeds."""
                    },
                    {
                        "heading": "Optical Transmission Windows",
                        "text": "• <b>850 nm Window:</b> Early systems; dominated by high Rayleigh scattering (~2-3 dB/km).<br/>• <b>1310 nm Window (O-Band):</b> Zero-material dispersion point in standard silica fiber; attenuation ~0.35 dB/km.<br/>• <b>1550 nm Window (C-Band):</b> Lowest attenuation (~0.18-0.20 dB/km); ideal for long-haul amplified DWDM links with Erbium-Doped Fiber Amplifiers (EDFA)."
                    }
                ]
            }
        ]
    }
]

pdf_path = os.path.join("generated_pdfs", "JNTUGV_MEOC_R23_Complete_Exam_Guide.pdf")
build_subject_pdf(pdf_path, "Microwave Engineering & Optical Communications", "R2341041", meoc_data)
