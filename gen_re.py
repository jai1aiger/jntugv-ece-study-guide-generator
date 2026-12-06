# -*- coding: utf-8 -*-
import os
import sys

from generate_all_subject_pdfs import build_subject_pdf

re_data = [
    {
        "unit_title": "UNIT - I: INTRODUCTION & THE RADAR RANGE EQUATION",
        "syllabus": "Nature of Radar, Maximum Unambiguous Range, Radar Waveforms, Radar Block Diagram and Operation, Simple form of Radar Equation, Radar Frequencies and Applications, Prediction of Range Performance, Minimum Detectable Signal, Receiver Noise and SNR, Integration of Radar Pulses, Transmitter Power, Radar Cross Section (RCS) of simple and complex targets, PRF and Range Ambiguities.",
        "two_markers": [
            {
                "q": "Define Maximum Unambiguous Range ($R_{un}$) and state its relation to Pulse Repetition Frequency (PRF).",
                "ans": "<b>Maximum Unambiguous Range ($R_{un}$):</b> The maximum line-of-sight distance a target can be positioned such that its reflected echo pulse returns to the radar before the subsequent pulse is transmitted: <b>$R_{un} = \\frac{c \\cdot T_p}{2} = \\frac{c}{2 \\cdot f_p}$</b>, where $c$ is the speed of light ($3 \\times 10^8\\text{ m/s}$), $T_p$ is Pulse Repetition Period, and $f_p$ is PRF. Echoes received from targets beyond $R_{un}$ appear as 'second-time-around' false range targets."
            },
            {
                "q": "What is Radar Cross Section (RCS, $\\sigma$) of a target and on what factors does it depend?",
                "ans": "<b>Radar Cross Section ($\\sigma$):</b> A quantitative measure of the target's ability to intercept and reflect incident radar electromagnetic energy back toward the receiver: $\\sigma = \\lim_{R \\to \\infty} 4\\pi R^2 \\frac{|E_r|^2}{|E_i|^2}$. It depends on: (1) Target physical geometry and aspect angle, (2) Electrical size relative to wavelength $\\lambda$, (3) Material composition/surface conductivity, and (4) Radar signal polarization."
            },
            {
                "q": "Distinguish between Coherent and Non-Coherent Pulse Integration in radar receivers.",
                "ans": "• <b>Coherent Integration (Predetection):</b> Performed prior to the envelope detector; preserves both amplitude and RF/IF phase information, summing echo signals on a voltage basis: $(S/N)_{out} = N \\cdot (S/N)_{single}$.<br/>• <b>Non-Coherent Integration (Postdetection):</b> Performed after envelope detection; discards phase information and sums detected video pulse envelopes, resulting in an integration improvement factor proportional to $\\sim N^{0.7}$ to $\\sqrt{N}$ due to noise-noise cross products."
            },
            {
                "q": "Why is the Duplexer an indispensable component in a monostatic pulsed radar system?",
                "ans": "A <b>Duplexer</b> acts as an ultra-fast, high-power microwave switch (gas discharge ATR/TR tube or ferrite circulator) that connects the common antenna to the high-power megawatt transmitter during pulse transmission while isolating the delicate microvolt receiver (isolation &gt;60 dB) from burnout. Immediately upon pulse termination, it switches the antenna to the receiver."
            }
        ],
        "five_markers": [
            {
                "q": "Derive the fundamental Radar Range Equation in terms of transmitted power, antenna gain, radar cross-section, and minimum detectable signal.",
                "sections": [
                    {
                        "heading": "Propagation Geometry & Derivation Steps",
                        "text": "Consider a monostatic radar transmitting peak power $P_t$ through an omnidirectional isotropic radiator. At line-of-sight distance $R$, the power is uniformly distributed across a sphere of radius $R$:",
                        "diagram": """  Radar System                                Target (RCS = sigma)
   +-------------+       Transmitted Pulse        +--------------+
   | Transmitter | ===== (Pt, G, lambda) =======> | Intercepts   |
   | & Receiver  | <==== Echo (Pr ~ 1 / R^4) ==== | & Reflects   |
   +-------------+                                +--------------+
   |<---------------------- Range R ---------------------------->|"""
                    },
                    {
                        "heading": "Power Density Calculations",
                        "text": "1. <b>Isotropic Power Density:</b> Power density at distance $R$: $P_{iso} = \\frac{P_t}{4\\pi R^2}\\text{ W/m}^2$.<br/>2. <b>Directive Antenna Gain ($G$):</b> Focusing the energy with a directional antenna of gain $G$: $P_D = \\frac{P_t G}{4\\pi R^2}\\text{ W/m}^2$.<br/>3. <b>Target Interception:</b> The target intercepts and re-radiates power proportional to its Radar Cross Section $\\sigma$: $P_{re} = \\frac{P_t G \\sigma}{4\\pi R^2}\\text{ W}$.<br/>4. <b>Reflected Echo Power Density at Radar:</b> The reflected wave expands spherically across distance $R$ back to the radar: $P_r' = \\frac{P_{re}}{4\\pi R^2} = \\frac{P_t G \\sigma}{(4\\pi)^2 R^4}\\text{ W/m}^2$.<br/>5. <b>Received Echo Power ($P_r$):</b> The receiving antenna with effective aperture area $A_e$ captures power: $P_r = P_r' \\cdot A_e = \\frac{P_t G \\sigma A_e}{(4\\pi)^2 R^4}$."
                    },
                    {
                        "heading": "Maximum Range Formulation",
                        "text": "Using the antenna relationship between Gain and Effective Aperture: $A_e = \\frac{G \\lambda^2}{4\\pi}$, the received power is expressed as:<br/>$$P_r = \\frac{P_t G^2 \\lambda^2 \\sigma}{(4\\pi)^3 R^4}$$<br/>Setting $P_r$ to the <b>Minimum Detectable Signal ($S_{min}$)</b> yields the classical Radar Range Equation:<br/><b>$$R_{max} = \\left[ \\frac{P_t G^2 \\lambda^2 \\sigma}{(4\\pi)^3 S_{min}} \\right]^{1/4}$$</b><br/>This fourth-power law demonstrates that doubling the detection range requires a sixteen-fold ($2^4 = 16$) increase in transmitted peak power."
                    }
                ]
            },
            {
                "q": "Explain the operational principle of a Pulsed Radar system with a functional block diagram describing the role of each subsystem.",
                "sections": [
                    {
                        "heading": "Pulsed Radar System Architecture",
                        "text": "A standard pulsed monostatic radar alternately transmits short high-energy electromagnetic RF bursts and listens during the quiet inter-pulse periods for faint returned echoes.",
                        "diagram": """+--------------------+      +--------------------+      +--------------------+
|  Pulse Modulator   | ---> |  RF Magnetron /    | ---> |     Duplexer       | <===> [ Common Antenna ]
|  (PRF Generator)   |      |  Power Amplifier   |      |  (TR / ATR Switch) |
+--------------------+      +--------------------+      +---------+----------+
          |                                                       |
          | Trigger Sync                                          v
          |                                             +--------------------+
          |                                             |  RF Mixer & LNA    | <--- [ Local Oscillator ]
          |                                             +---------+----------+
          |                                                       |
          |                                                       v
          |                                             +--------------------+
          |                                             |  IF Amplifier      |
          |                                             +---------+----------+
          |                                                       |
          v                                                       v
+--------------------+                                  +--------------------+
| Display Sweep (PPI)| <=============================== |  Envelope Detector |
+--------------------+           Video Signal           +--------------------+"""
                    },
                    {
                        "heading": "Functional Operation of Core Subsystems",
                        "text": "1. <b>Pulse Modulator:</b> Generates repetitive high-voltage DC pulses of duration $\\tau$ at Pulse Repetition Frequency $f_p$ to trigger the transmitter oscillator.<br/>2. <b>RF Transmitter (Magnetron/Klystron):</b> Converts DC pulses into high-power bursts of microwave energy.<br/>3. <b>Duplexer:</b> Gas-discharge TR cell providing microsecond isolation switching between transmit and receive paths.<br/>4. <b>Superheterodyne Receiver:</b> Low-noise mixer and local oscillator down-converting faint gigahertz echoes to a standard intermediate frequency (IF, e.g., 30/60 MHz).<br/>5. <b>IF Amplifier & Matched Filter:</b> Provides the bulk of receiver gain while maximizing signal-to-noise ratio.<br/>6. <b>Plan Position Indicator (PPI):</b> Displays target range (radial deflection) and azimuth angle (rotational sweep)."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - II: CW AND FREQUENCY MODULATED (FM-CW) RADARS",
        "syllabus": "Doppler Effect, CW Radar Block Diagram and operation, Isolation between Transmitter & Receiver, Non-zero IF Receiver, Applications, FM-CW Radar, Range and Doppler measurement, Approaching vs Receding targets, FM-CW Altimeter, Multiple Frequency CW Radar.",
        "two_markers": [
            {
                "q": "Formulate the Doppler frequency shift ($f_d$) for a radar target moving with relative radial velocity $v_r$.",
                "ans": "When an electromagnetic wave of wavelength $\\lambda$ reflects from a target moving at relative radial velocity $v_r$, the total round-trip path changes at rate $2 v_r$. The resulting Doppler frequency shift is: <b>$f_d = \\frac{2 v_r}{\\lambda} = \\frac{2 v_r f_0}{c}$</b>. If the target velocity vector is inclined at angle $\\theta$ to the radar line-of-sight: $f_d = \\frac{2 v \\cos\\theta}{\\lambda}$."
            },
            {
                "q": "Why is simple CW radar unable to measure the distance (range) to a stationary target?",
                "ans": "A simple CW radar transmits a continuous, unmodulated sinusoidal carrier wave lacking temporal timing markers (time reference). Because echo signals from stationary targets undergo zero Doppler shift and zero amplitude modulation, the round-trip propagation time delay ($t = 2R/c$) cannot be determined."
            },
            {
                "q": "What is the primary advantage of a Non-Zero IF Receiver over a Homodyne (Zero IF) receiver in CW radar?",
                "ans": "A homodyne CW receiver down-converts directly to baseband (DC), where severe <b>flicker ($1/f$) noise</b> generated by the crystal detector destroys receiver sensitivity for slow-moving targets. A Non-Zero IF receiver shifts the Doppler signal onto an intermediate frequency carrier (e.g., 30 MHz) using sideband mixing, operating above the $1/f$ noise corner."
            },
            {
                "q": "Explain how an FM-CW radar differentiates between an approaching target and a receding target.",
                "ans": "In FM-CW radar with triangular linear modulation, the beat frequency during up-sweep is $f_{b(up)} = |f_r - f_d|$ and during down-sweep is $f_{b(down)} = |f_r + f_d|$. For an <b>approaching target</b> ($f_d &gt; 0$), $f_{b(down)} &gt; f_{b(up)}$. For a <b>receding target</b> ($f_d &lt; 0$), $f_{b(up)} &gt; f_{b(down)}$."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the operational principle of Continuous Wave (CW) Doppler Radar with a neat block diagram and derive the Doppler frequency equation.",
                "sections": [
                    {
                        "heading": "Doppler Shift Principle & Derivation",
                        "text": "The operation of CW Doppler radar is based on the Doppler effect: when there is relative radial motion between radar and target, the frequency of the returned echo shifts by an amount proportional to target radial velocity.",
                        "diagram": """   CW Transmitter (f0)
   +-------------------+              Transmitted Continuous Wave (f0)
   |  RF Generator /   | =============================================> [ Target ]
   |  Klystron Source  |                                              (Velocity = vr)
   +---------+---------+              Received Shifted Echo (f0 +- fd)
             |                 <=============================================
             | Reference Sample (f0)
             v
   +---------+---------+          +--------------------+          +--------------------+
   |  Balanced Mixer / | -------> | Audio / Doppler    | -------> | Frequency Counter/ |
   |  Detector         |  (fd)    | Amplifier & Filter |          | Speed Indicator    |
   +-------------------+          +--------------------+          +--------------------+"""
                    },
                    {
                        "heading": "Mathematical Derivation",
                        "text": "Let range to target be $R$. Total round-trip distance is $2R$, containing total phase cycles $\\phi = 2\\pi \\frac{2R}{\\lambda} = \\frac{4\\pi R}{\\lambda}\\text{ rad}$.<br/>Differentiating phase with respect to time yields the angular Doppler frequency:<br/>$$\\omega_d = 2\\pi f_d = \\frac{d\\phi}{dt} = \\frac{4\\pi}{\\lambda} \\frac{dR}{dt} = \\frac{4\\pi}{\\lambda} v_r$$<br/>$$\\mathbf{f_d = \\frac{2 v_r}{\\lambda} = \\frac{2 v_r f_0}{c}}$$<br/>where $v_r = -dR/dt$ is relative radial velocity."
                    },
                    {
                        "heading": "Transmitter-Receiver Isolation Problem",
                        "text": "Because CW radar transmits and receives simultaneously, continuous transmitter spillover power into the receiver can saturate sensitive low-noise amplifiers. Isolation is achieved by: (1) Using two separate, physically isolated directional horn antennas, (2) Inserting balanced ferrite circulators, and (3) Introducing intentional feedthrough sample cancellation circuits."
                    }
                ]
            },
            {
                "q": "Describe the principle and operation of a Frequency Modulated CW (FM-CW) Radar Altimeter and derive the range expression.",
                "sections": [
                    {
                        "heading": "Linear Triangular Modulation Principle",
                        "text": "FM-CW radar overcomes the range-blindness of pure CW radar by frequency-modulating the transmitted carrier with a linear triangular waveform across bandwidth $\\Delta f$ over modulation period $f_m$.",
                        "diagram": """Frequency ^
          |  Transmitted: f(t)        /\\              /\\
          |    ---.                  /  \\            /  \\
          |        ---.             /    \\          /    \\
          |  Received: f(t - t_d)  /  /\\  \\        /  /\\  \\   fb = Beat Frequency
          |                       /  /  \\  \\      /  /  \\  \\  (proportional to Range R)
          |                      /  /    \\  \\    /  /    \\  \\
          +---------------------+--+------+--+--+--+------+--+-----> Time (t)
                                <-> Delay td = 2R / c"""
                    },
                    {
                        "heading": "Derivation of Range from Beat Frequency",
                        "text": "For a stationary target at distance $R$, echo delay is $t_d = 2R/c$.<br/>During the linear frequency slope ($T = 1/(2f_m)$), the rate of frequency change is $\\frac{df}{dt} = \\frac{\\Delta f}{1/(2f_m)} = 2 f_m \\Delta f$.<br/>The instantaneous frequency difference (Beat Frequency $f_b$) between transmitted and received signals is:<br/>$$f_b = \\left( \\frac{df}{dt} \\right) \\cdot t_d = (2 f_m \\Delta f) \\cdot \\left(\\frac{2R}{c}\\right) = \\frac{4 R f_m \\Delta f}{c}$$<br/>Solving explicitly for target Range $R$:<br/><b>$$R = \\frac{c \\cdot f_b}{4 f_m \\Delta f}$$</b>"
                    },
                    {
                        "heading": "FM-CW Airborne Radio Altimeter Implementation",
                        "text": "Aircraft radio altimeters operate in the 4.2-4.4 GHz band. Beat frequency $f_b$ is measured by a frequency counter directly calibrated in altitude feet/meters, providing continuous, accurate terrain clearance measurements down to zero altitude during blind landing operations."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - III: MTI AND PULSE DOPPLER RADAR",
        "syllabus": "MTI Radar with Power Amplifier Transmitter, Delay Line Cancellers, Filter characteristics, Blind speeds and mitigation (Staggered PRFs), Double cancellation, Range Gated Doppler Filters, MTI limitations, Non-coherent MTI, MTI vs Pulse Doppler radar.",
        "two_markers": [
            {
                "q": "What are Blind Speeds in an MTI Radar and what condition produces them?",
                "ans": "<b>Blind Speeds ($v_b$):</b> Specific target radial velocities at which moving targets produce Doppler frequency shifts equal to exact integer multiples of the radar's Pulse Repetition Frequency ($f_d = n \\cdot f_p$). The Doppler phase shift per pulse period becomes an exact multiple of $2\\pi$, causing the delay-line canceller to cancel the moving target echo along with stationary clutter: <b>$v_b = \\frac{n \\lambda f_p}{2} = \\frac{n \\lambda}{2 T_p}$</b> (for $n = 1, 2, 3...$)."
            },
            {
                "q": "Why is Staggered PRF employed in modern MTI radars?",
                "ans": "Operating with a single fixed PRF produces low, frequently encountered blind speeds. <b>Staggered PRF</b> cycles the inter-pulse period across two or more alternating intervals ($T_1, T_2, T_3$), shifting the first composite blind speed to the least common multiple of individual blind speeds, moving it well outside the aircraft velocity operating envelope."
            },
            {
                "q": "Differentiate between an MTI Radar and a Pulse Doppler Radar.",
                "ans": "<b>MTI Radar:</b> Operates with a <b>Low PRF</b> chosen to guarantee unambiguous range measurement ($R_{un}$ large), accepting severe Doppler ambiguities and resolving clutter via time-domain delay line cancellers.<br/><b>Pulse Doppler Radar:</b> Operates with a <b>High PRF</b> chosen to avoid Doppler ambiguities, ensuring unambiguous velocity measurements, and uses banks of narrow range-gated Doppler filters."
            },
            {
                "q": "Explain the role of the COHO (Coherent Oscillator) in an MTI Radar receiver.",
                "ans": "The <b>COHO (Coherent Oscillator)</b> operates at intermediate frequency (IF) and supplies a stable reference signal to phase-lock the radar receiver, preserving phase coherence with transmitted RF pulses so Doppler phase shifts can be accurately extracted in the phase detector."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the operation of an MTI Radar system using a Power Amplifier transmitter with a neat block schematic.",
                "sections": [
                    {
                        "heading": "MTI Radar Architecture (Power Amplifier Type)",
                        "text": "Moving Target Indication (MTI) radars detect moving target echoes against overwhelming stationary clutter reflections (ground, rain, sea) by exploiting Doppler phase changes across successive pulses.",
                        "diagram": """              +------------------------------------------+
              | STALO (Stable Local Oscillator - f_RF)   |
              +--------------------+---------------------+
                                   |
                                   v
+------------------+      +--------+---------+      +--------------------+
|  Pulse Modulator | ---> | Klystron / TWA   | ---> |     Duplexer       | <===> [ Antenna ]
|  (Trigger Sync)  |      | Power Amplifier  |      +---------+----------+
+------------------+      +--------+---------+                |
                                   ^                          v
                                   | RF Upconversion+---+-----+----+
+------------------+               |                | Balanced     |
|      COHO        | --------------+                | Mixer (IF)   |
| (Reference f_IF) |                                +-----+--------+
+--------+---------+                                      |
         |                                                v
         | Reference Phase                      +---------+----------+
         +------------------------------------> |   Phase Detector   |
                                                +---------+----------+
                                                          | Video Pulses
                                                          v
                                                [ Delay Line Canceller ] ===> [ MTI Display ]"""
                    },
                    {
                        "heading": "Phase Coherence Generation",
                        "text": "1. <b>STALO:</b> Highly stable local oscillator providing local reference at microwave frequency $f_{RF}$.<br/>2. <b>COHO:</b> Stable IF oscillator operating at $f_{IF}$. Their mixer product ($f_{RF} + f_{IF}$) provides the drive signal amplified by the Klystron/TWT power amplifier.<br/>3. Because the transmitted signal is synthesized directly from the STALO and COHO, the receiver possesses a continuous phase reference."
                    },
                    {
                        "heading": "Delay Line Canceller Operation",
                        "text": "The Phase Detector produces bipolar video pulses with amplitudes proportional to $\\sin(\\omega_d t + \\phi_0)$. Stationary clutter returns have constant pulse amplitudes across cycles ($f_d = 0$), whereas moving targets produce sinusoidal envelope fluctuations at Doppler rate $f_d$. Subtracting the preceding pulse delayed by period $T$ eliminates stationary clutter, passing only moving target signals."
                    }
                ]
            },
            {
                "q": "Derive the frequency response characteristic of a Single Delay Line Canceller and explain Blind Speeds with mitigation methods.",
                "sections": [
                    {
                        "heading": "Single Delay Line Canceller Architecture",
                        "text": "The single delay line canceller subtracts the input video signal $v(t)$ from its replica delayed by one pulse repetition interval $T = 1/f_p$.",
                        "diagram": """   Input Video v(t) ------------------------+
          |                                  |
          |       +--------------------+     |
          +-----> | Delay Line (T = 1/fp) |    |
                  +---------+----------+     |
                            |                v
                            +------------> ( - ) ===> Output v_out(t) = v(t) - v(t - T)"""
                    },
                    {
                        "heading": "Derivation of Transfer Function and Frequency Response",
                        "text": "Let input signal from a moving target be $v_1(t) = A \\sin(2\\pi f_d t)$.<br/>The output after subtracting the delayed signal is:<br/>$$v_{out}(t) = A \\sin(2\\pi f_d t) - A \\sin(2\\pi f_d (t - T))$$<br/>Using trigonometric identity $\\sin A - \\sin B = 2 \\sin\\left(\\frac{A-B}{2}\\right) \\cos\\left(\\frac{A+B}{2}\\right)$:<br/>$$v_{out}(t) = 2 A \\sin(\\pi f_d T) \\cos\\left(2\\pi f_d t - \\pi f_d T\\right)$$<br/>The frequency response amplitude characteristic $|H(f_d)|$ is:<br/><b>$$|H(f_d)| = 2 \\left| \\sin(\\pi f_d T) \\right|$$</b>",
                        "diagram": """Amplitude Response |H(fd)|
   ^
 2 |        /\\            /\\            /\\
   |       /  \\          /  \\          /  \\
 0 +------+----+--------+----+--------+----+--------> Doppler Frequency (fd)
   0      fp/2  fp    3fp/2  2fp    5fp/2  3fp
         (Peak) (Blind)     (Blind)       (Blind)"""
                    },
                    {
                        "heading": "Blind Speed Condition & Mitigation",
                        "text": "Canceller response drops to zero whenever $\\sin(\\pi f_d T) = 0$, occurring at $f_d = n / T = n f_p$. Substituting $f_d = 2 v_r / \\lambda$ yields the Blind Speed equation:<br/><b>$$v_b = \\frac{n \\lambda f_p}{2} \\quad (n = 1, 2, 3...)$$</b><br/>• <b>Mitigation via Staggered PRF:</b> Alternating two pulse repetition periods $T_1$ and $T_2$ (ratio $p/q$) shifts the first blind speed to: $v_{b,stagger} = \\frac{p + q}{2} v_{b,fixed}$, extending unambiguous target velocity detection."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - IV: TRACKING RADAR TECHNIQUES & RADAR SUBSYSTEMS",
        "syllabus": "Tracking Radar, Sequential Lobing, Conical Scan, Amplitude Comparison Monopulse (one and two coordinates), Phase Comparison Monopulse, Target reflection characteristics and Angular accuracy, Tracking in range, Acquisition and scanning patterns, Duplexers (Branch and Balanced), Radomes.",
        "two_markers": [
            {
                "q": "Why is Monopulse tracking superior to Conical Scan tracking in military applications?",
                "ans": "Conical scanning measures tracking errors over multiple sequential pulses during antenna beam rotation; therefore, rapid target echo amplitude fluctuations (<b>Target Glint / Scintillation</b>) distort error signals and break lock. <b>Monopulse radar</b> compares return signals received across four simultaneous antenna feed quadrants on a <b>single pulse</b> basis, making angular tracking immune to target amplitude fluctuations."
            },
            {
                "q": "What is the function of a Balanced Duplexer in high-power radar transmitters?",
                "ans": "A <b>Balanced Duplexer</b> incorporates two 3-dB $90^\\circ$ sidewall waveguide couplers and two TR tubes. It provides broader bandwidth than branch-type duplexers, handles megawatt peak powers, and prevents power reflections back into the transmitter."
            },
            {
                "q": "Explain the purpose of a Radome and state its primary design requirements.",
                "ans": "A <b>Radome</b> is a protective weatherproof dielectric enclosure surrounding radar antennas without impeding RF transmission. Key requirements: (1) Minimal dielectric transmission loss ($\tan\\delta \\ll 0.001$), (2) Thickness tuned to half-dielectric wavelength ($d = n\\lambda_d / 2$) to eliminate reflection, and (3) High mechanical aerodynamic strength."
            },
            {
                "q": "Define Target Glint (Angle Scintillation) in tracking radars.",
                "ans": "Target glint is apparent jitter of the radar tracking center caused by phase interference among scattered returns from different reflecting facets of a complex distributed target (e.g., aircraft wingtips vs fuselage), shifting the apparent tracking center outside the target's physical dimensions."
            }
        ],
        "five_markers": [
            {
                "q": "Explain Amplitude Comparison Monopulse Tracking Radar in one and two coordinate planes with a neat block diagram and feed configuration.",
                "sections": [
                    {
                        "heading": "Monopulse Tracking Concept",
                        "text": "Amplitude comparison monopulse radar estimates angular tracking errors by comparing the relative amplitudes of return echoes received simultaneously by multiple overlapping offset antenna beam lobes generated by a single pulse.",
                        "diagram": """   Four-Horn Feed Cluster:                  Beam Pattern Overlap:
        +-------+-------+                           /\\     /\\
        |   A   |   B   |                          /  \\   /  \\
        +-------+-------+                         /    \\ /    \\
        |   C   |   D   |                        /      X      \\
        +-------+-------+                       +------+-------+------+
                                                -theta  Boresight +theta"""
                    },
                    {
                        "heading": "Microwave Comparator (Hybrid Junctions) Circuit",
                        "text": "The four feed horn outputs ($A, B, C, D$) feed a passive waveguide hybrid comparator network producing three distinct RF channels: Sum ($\\Sigma$), Elevation Difference ($\\Delta_{EL}$), and Azimuth Difference ($\\Delta_{AZ}$).",
                        "diagram": """ Feed Horns:
  A --------+
            +==> [ Hybrid 1 ] ---> (A + B) ----+==> [ Hybrid 3 ] ===> SUM SIGNAL: Sigma = (A + B + C + D)
  B --------+                                  |
                                               +==> [ Hybrid 4 ] ===> AZIMUTH DIFF: Delta_AZ = (A+C) - (B+D)
  C --------+
            +==> [ Hybrid 2 ] ---> (C + D) ----+==> [ Hybrid 5 ] ===> ELEVATION DIFF: Delta_EL = (A+B) - (C+D)
  D --------+"""
                    },
                    {
                        "heading": "Error Detection and Tracking Loop",
                        "text": "1. <b>Sum Signal ($\\Sigma$):</b> Used for target detection, range timing measurement, and AGC normalization.<br/>2. <b>Difference Signals ($\\Delta$):</b> At antenna boresight, $\\Delta_{AZ} = 0$ and $\\Delta_{EL} = 0$. Off-axis target displacements produce non-zero difference amplitudes with phases indicative of displacement direction ($+180^\\circ$ or $0^\\circ$ relative to $\\Sigma$).<br/>3. Phase-sensitive detectors compute normalized error signals: $\\text{Error} = \\frac{\\Delta}{\\Sigma} \\cos\\phi$, which drive antenna servo motors to align boresight with the target."
                    }
                ]
            },
            {
                "q": "Describe the construction and operation of a Balanced Duplexer using waveguide hybrid tees and TR tubes during transmission and reception.",
                "sections": [
                    {
                        "heading": "Balanced Duplexer Architecture",
                        "text": "A Balanced Duplexer utilizes two $3\\text{-dB } 90^\\circ$ Short-Slot Hybrid Couplers flanking two identical Gas-Discharge Transmit-Receive (TR) switches to route high transmit power and faint received echoes safely.",
                        "diagram": """+---------------------+                           +---------------------+
| HIGH-POWER RADAR    | === Port 1                 | DUMMY RESISTIVE     |
| TRANSMITTER (Pt)    |                            | LOAD (Matched)      |
+----------+----------+                            +----------+----------+
           |                                                  ^
           v                                                  | Port 4
     +-----+-----+                                      +-----+-----+
     | 3-dB 90   | === Path A: [ TR Tube 1 (Gas) ] ===> | 3-dB 90   | === Port 2 ==> [ ANTENNA ]
     | Hybrid    |                                      | Hybrid    |
     | Coupler 1 | === Path B: [ TR Tube 2 (Gas) ] ===> | Coupler 2 | === Port 3 ==> [ SENSITIVE RECEIVER ]
     +-----------+                                      +-----------+"""
                    },
                    {
                        "heading": "Operation During High-Power Transmission",
                        "text": "• High RF pulse from transmitter enters Coupler 1.<br/>• The high electric field ionizes gas in both TR tubes, creating short-circuit plasma reflective boundaries.<br/>• The incident power reflects completely off the ionized TR tubes back into Coupler 1, where phase shifts recombine 100% of the energy out of Port 2 to the antenna, with zero power reaching the receiver."
                    },
                    {
                        "heading": "Operation During Low-Power Reception",
                        "text": "• Weak microvolt echo arrives from antenna into Coupler 2.<br/>• The received power is too faint to ionize the TR tubes, so it passes through both tubes into Coupler 1.<br/>• Inside Coupler 1, phase cancellations divert all incoming echo power directly to the receiver, preventing loss to the transmitter or dummy load."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - V: DETECTION OF RADAR SIGNALS IN NOISE",
        "syllabus": "Matched Filter Receiver (Response characteristics and mathematical derivation), Correlation detection, Radar detection criteria (Neyman-Pearson, Likelihood ratio), Detector characteristics, Automatic Detection, Constant False Alarm Rate (CFAR) Receiver.",
        "two_markers": [
            {
                "q": "Define the Matched Filter and state its fundamental property in radar receivers.",
                "ans": "A <b>Matched Filter</b> is an optimal linear filter designed to maximize the output peak Signal-to-Noise Ratio (SNR) in the presence of additive white Gaussian noise. Its impulse response is the time-reversed, delayed replica of the transmitted radar waveform: <b>$h(t) = k \\cdot s^*(t_0 - t)$</b>, yielding maximum peak output SNR independent of waveform shape: <b>$(S/N)_{max} = \\frac{2E}{N_0}$</b>, where $E$ is total pulse energy and $N_0/2$ is noise power spectral density."
            },
            {
                "q": "Why is a Constant False Alarm Rate (CFAR) receiver required in automated radar systems?",
                "ans": "Fixed threshold detection causes automatic radar computers to become flooded with false target tracks whenever clutter or background noise fluctuates. A <b>CFAR receiver</b> dynamically evaluates local clutter power in surrounding range cells to adaptively adjust the detection threshold, maintaining a stable, constant false-alarm probability ($P_{fa}$)."
            },
            {
                "q": "State the Neyman-Pearson detection criterion commonly used in radar systems.",
                "ans": "The <b>Neyman-Pearson criterion</b> maximizes the probability of detection ($P_d$) for a specified, tolerable maximum probability of false alarm ($P_{fa}$). It establishes the decision threshold via the likelihood ratio test: $\\Lambda(r) = \\frac{p(r|H_1)}{p(r|H_0)} \\ge \\lambda$."
            },
            {
                "q": "What is the relationship between the Matched Filter and a Cross-Correlator?",
                "ans": "The matched filter and the cross-correlator are mathematically identical linear detection operations. The output of a matched filter sampled at $t = t_0$ equals the continuous cross-correlation between the received noisy signal $y(t)$ and the known reference radar pulse $s(t)$ evaluated at time offset $\\tau$: $R_{ys}(\\tau) = \\int y(t) s(t - \\tau) dt$."
            }
        ],
        "five_markers": [
            {
                "q": "Derive the frequency response transfer function of a Matched Filter and prove that maximum output SNR depends solely on pulse energy and noise spectral density.",
                "sections": [
                    {
                        "heading": "Matched Filter Mathematical Formulation",
                        "text": "Let $s(t)$ be the known transmitted radar pulse with Fourier transform $S(f)$, and let the input be corrupted by additive white Gaussian noise $n(t)$ with zero mean and two-sided power spectral density $P_n(f) = N_0 / 2\\text{ W/Hz}$.",
                        "diagram": """Input: y(t) = s(t) + n(t) ===> [ Linear Filter H(f) ] ===> Output: y_out(t) = s_out(t) + n_out(t)
                                                                 Sample at t = t0 for Max SNR!"""
                    },
                    {
                        "heading": "Derivation of Transfer Function $H(f)$",
                        "text": "The output peak signal voltage at sampling instant $t_0$ is:<br/>$s_o(t_0) = \\int_{-\\infty}^{\\infty} S(f) H(f) e^{j 2\\pi f t_0} df$<br/>The output mean noise power is:<br/>$N = \\frac{N_0}{2} \\int_{-\\infty}^{\\infty} |H(f)|^2 df$<br/>The output Signal-to-Noise Ratio (SNR) is:<br/>$$\\frac{S}{N} = \\frac{\\left| \\int_{-\\infty}^{\\infty} S(f) H(f) e^{j 2\\pi f t_0} df \\right|^2}{\\frac{N_0}{2} \\int_{-\\infty}^{\\infty} |H(f)|^2 df}$$"
                    },
                    {
                        "heading": "Application of Schwarz's Inequality",
                        "text": "Using Schwarz's inequality $\\left| \\int A(f) B(f) df \\right|^2 \\le \\int |A(f)|^2 df \\cdot \\int |B(f)|^2 df$, we identify $A(f) = H(f)$ and $B(f) = S(f) e^{j 2\\pi f t_0}$.<br/>Equality holds if and only if $A(f) = k \\cdot B^*(f)$:<br/><b>$$H(f) = k \\cdot S^*(f) e^{-j 2\\pi f t_0}$$</b><br/>Taking the inverse Fourier transform proves that the impulse response is a time-reversed delayed replica: <b>$h(t) = k \\cdot s^*(t_0 - t)$</b>."
                    },
                    {
                        "heading": "Maximum Peak SNR Formula",
                        "text": "Substituting optimal $H(f)$ back into the SNR expression yields:<br/>$$\\left(\\frac{S}{N}\\right)_{max} = \\frac{\\int_{-\\infty}^{\\infty} |S(f)|^2 df}{\\frac{N_0}{2}} = \\frac{E}{\\frac{N_0}{2}} = \\mathbf{\\frac{2E}{N_0}}$$<br/>where $E = \\int_{-\\infty}^{\\infty} s^2(t) dt$ is total pulse energy. This proves that detection performance in white noise is determined <i>only</i> by signal energy $E$, completely independent of modulation bandwidth or pulse shape."
                    }
                ]
            },
            {
                "q": "Explain the operational principle and architecture of a Cell-Averaging Constant False Alarm Rate (CA-CFAR) Detector with a neat schematic.",
                "sections": [
                    {
                        "heading": "Need for Adaptive Thresholding (CFAR)",
                        "text": "In real-world environments, radar clutter and noise are non-stationary, varying significantly across terrain, sea states, and weather conditions. A fixed detection threshold causes false alarm rates to spike, blinding automated tracking processors.",
                        "diagram": """   Leading Reference Cells        Guard Cells     Cell Under Test    Guard Cells     Lagging Reference Cells
  +----+----+----+----+----+----+     +----+     +---------------+     +----+     +----+----+----+----+----+----+
  | X1 | X2 | X3 | X4 | X5 | X6 |     | G1 |     |   CUT (Y)     |     | G2 |     | X7 | X8 | X9 |X10 |X11 |X12 |
  +----+----+----+----+----+----+     +----+     +---------------+     +----+     +----+----+----+----+----+----+
                 |                                       |                                       |
                 v                                       |                                       v
         [ Sum Leading: S1 ]                             |                               [ Sum Lagging: S2 ]
                 |                                       |                                       |
                 +-------------------+                   |                   +-------------------+
                                     |                   |                   |
                                     v                   v                   v
                                    [ Estimate Clutter Power Level Z = (S1 + S2) / N ]
                                                         |
                                                         v
                                       [ Adaptive Threshold: T = alpha * Z ]
                                                         |
                                                         v
                                              [ Comparator: Y >= T ? ]
                                                         |
                                        +----------------+----------------+
                                        |                                 |
                                        v                                 v
                                 Target Detected!                   Noise Only"""
                    },
                    {
                        "heading": "Operational Mechanism of CA-CFAR",
                        "text": "1. <b>Cell Under Test (CUT):</b> The specific radar range cell currently evaluated for target presence.<br/>2. <b>Guard Cells:</b> Immediate neighboring cells excluded from background estimation to prevent target echo energy from leaking into clutter power estimates.<br/>3. <b>Reference Window Cells ($N$):</b> $N$ reference cells (half leading, half lagging) averaged to obtain noise power estimate $Z$: $Z = \\frac{1}{N}\\sum_{i=1}^N X_i$.<br/>4. <b>Threshold Calculation:</b> The adaptive threshold is set to $T = \\alpha \\cdot Z$, where scaling constant $\\alpha = N(P_{fa}^{-1/N} - 1)$ sets false alarm probability.<br/>5. <b>Detection Decision:</b> If sample $Y \\ge T$, a valid target detection is registered; otherwise, it is dismissed as background noise."
                    }
                ]
            }
        ]
    }
]

pdf_path = os.path.join("generated_pdfs", "JNTUGV_RE_R23_Complete_Exam_Guide.pdf")
build_subject_pdf(pdf_path, "RADAR Engineering", "R2341044A", re_data)
