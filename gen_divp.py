# -*- coding: utf-8 -*-
import os
import sys

from generate_all_subject_pdfs import build_subject_pdf

divp_data = [
    {
        "unit_title": "UNIT - I: FUNDAMENTALS OF IMAGE PROCESSING & IMAGE TRANSFORMS",
        "syllabus": "Basic steps of Digital Image Processing, Sampling and Quantization, Pixel relationships (Neighbors, Adjacency, Connectivity, Distance metrics), 2D-DFT, Discrete Cosine Transform (DCT), Discrete Wavelet Transform (DWT).",
        "two_markers": [
            {
                "q": "Define Image Sampling and Quantization. What determines spatial and gray-level resolution?",
                "ans": "<b>Sampling:</b> Digitization of the continuous spatial coordinate domain $(x, y)$ of an image into discrete matrix grid positions $(m, n)$. It determines the <b>spatial resolution</b> (total number of pixels, e.g., $M \\times N$).<br/><b>Quantization:</b> Digitization of continuous amplitude light intensity $f(x, y)$ into discrete integer brightness levels. It dictates the <b>gray-level/radiometric resolution</b> ($L = 2^k$ levels, where $k$ is bit-depth per pixel)."
            },
            {
                "q": "Explain 4-neighbors, 8-neighbors, and m-adjacency between pixels.",
                "ans": "• <b>4-Neighbors $N_4(p)$:</b> Coordinates $(x+1, y), (x-1, y), (x, y+1), (x, y-1)$ sharing horizontal and vertical edges with pixel $p(x, y)$.<br/>• <b>8-Neighbors $N_8(p)$:</b> Includes $N_4(p)$ plus the 4 diagonal neighbors $N_D(p)$.<br/>• <b>m-Adjacency (Modified Adjacency):</b> Two pixels $p$ and $q$ with intensity values from set $V$ are $m$-adjacent if: (1) $q \\in N_4(p)$, OR (2) $q \\in N_D(p)$ and the intersection set $N_4(p) \\cap N_4(q)$ contains no pixels with values from $V$. This eliminates ambiguous closed loop paths."
            },
            {
                "q": "Why is Discrete Cosine Transform (DCT) predominantly chosen over DFT in image compression standards like JPEG?",
                "ans": "DCT exhibits superior <b>Energy Compaction Property</b>, concentrating most of the image signal energy into a few low-frequency coefficients located at the top-left of the transform matrix. Furthermore, DCT uses exclusively real basis functions (cosine waves), completely avoiding complex arithmetic (imaginary parts) and preventing ringing artifacts caused by boundary discontinuities in DFT."
            },
            {
                "q": "State the difference between Continuous Wavelet Transform and Discrete Wavelet Transform (DWT).",
                "ans": "In Continuous Wavelet Transform (CWT), the scale parameter $a$ and translation parameter $b$ vary continuously over real numbers, resulting in massive computational redundancy. <b>DWT</b> restricts scales and shifts to discrete powers of two (dyadic grid: $a = 2^j, b = k 2^j$), enabling sub-band pyramid filtering with orthogonal perfect-reconstruction filter banks."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the fundamental steps in a Digital Image Processing System with a neat architectural block diagram.",
                "sections": [
                    {
                        "heading": "Fundamental Image Processing Chain",
                        "text": "Digital Image Processing encompasses a sequence of hardware and software stages transforming raw physical optical signals into actionable computer representations or enhanced visual forms.",
                        "diagram": """  [Physical Scene] ---> [Image Acquisition] (Sensor + Digitizer)
                                  |
                                  v
                        [Image Enhancement] (Spatial / Frequency Domain)
                                  |
                                  v
                        [Image Restoration] (Inverse Filtering / Noise Removal)
                                  |
                                  v
                      [Morphological Processing] (Dilation, Erosion, Boundaries)
                                  |
                                  v
                        [Image Segmentation] (Thresholding, Edge / Region Based)
                                  |
                                  v
                    [Representation & Description] (Boundary Coding / Descriptors)
                                  |
                                  v
                  [Object Recognition & Interpretation] ===> [Knowledge Base]"""
                    },
                    {
                        "heading": "Detailed Functional Descriptions",
                        "text": "1. <b>Image Acquisition:</b> An optical lens focuses scene illumination onto a 2D sensor array (CCD/CMOS), converting photons into electrical voltages which are sampled and quantized into matrix array $f(x, y)$.<br/>2. <b>Image Enhancement:</b> Process of accentuating specific visual features (e.g., contrast stretching, unsharp masking, high-pass filtering) without prior mathematical models of degradation.<br/>3. <b>Image Restoration:</b> An objective process aiming to recover an image that has been degraded by a known mathematical phenomenon (e.g., atmospheric turbulence, motion blur, sensor noise) via Wiener filtering.<br/>4. <b>Image Compression:</b> Techniques minimizing data size for storage and bandwidth-constrained transmission (e.g., JPEG, MPEG).<br/>5. <b>Segmentation & Recognition:</b> Partitioning image into constituent semantic objects and classifying extracted feature descriptors against a knowledge base."
                    }
                ]
            },
            {
                "q": "Formulate the 2D Discrete Fourier Transform (2D-DFT) and explain its key properties: Periodicity, Translation, Separability, and Convolution.",
                "sections": [
                    {
                        "heading": "Mathematical Formulation",
                        "text": "For an $M \\times N$ digital image $f(x, y)$, the 2D Discrete Fourier Transform $F(u, v)$ and its Inverse (2D-IDFT) are defined as:<br/><b>Forward 2D-DFT:</b><br/>$$F(u, v) = \\sum_{x=0}^{M-1} \\sum_{y=0}^{N-1} f(x, y) \\cdot e^{-j 2\\pi \\left(\\frac{ux}{M} + \\frac{vy}{N}\\right)}$$<br/><b>Inverse 2D-IDFT:</b><br/>$$f(x, y) = \\frac{1}{MN} \\sum_{u=0}^{M-1} \\sum_{v=0}^{N-1} F(u, v) \\cdot e^{j 2\\pi \\left(\\frac{ux}{M} + \\frac{vy}{N}\\right)}$$",
                        "diagram": """Spatial Domain f(x, y)                    Frequency Domain F(u, v)
+-----------------------+              +-----------------------+
|  Pixel Matrix         |   2D-DFT     |  Center: Low Freq     |
|  Spatial Edges &      | -----------> |  (Average Brightness) |
|  Textures             | <----------- |  Edges: High Freq     |
+-----------------------+   2D-IDFT    +-----------------------+"""
                    },
                    {
                        "heading": "Separability Property",
                        "text": "The 2D transform kernel is separable: $e^{-j 2\\pi (ux/M + vy/N)} = e^{-j 2\\pi ux/M} \\cdot e^{-j 2\\pi vy/N}$. This permits computing the 2D-DFT using successive 1D-DFTs: first along every row of the image, and then along every column of the row-transformed result, drastically reducing computational operations from $\\mathcal{O}(M^2 N^2)$ to $\\mathcal{O}(MN \\log_2(MN))$ with 1D-FFT."
                    },
                    {
                        "heading": "Translation & Periodicity",
                        "text": "• <b>Translation:</b> Multiplying $f(x, y)$ by $(-1)^{x+y}$ in spatial domain shifts the frequency origin $F(0, 0)$ exactly to the optical center $(M/2, N/2)$ of the frequency spectrum: $f(x, y)(-1)^{x+y} \\iff F(u - M/2, v - N/2)$.<br/>• <b>Periodicity:</b> The DFT and its inverse are infinitely periodic with periods $M$ and $N$: $F(u, v) = F(u + k_1 M, v + k_2 N)$."
                    },
                    {
                        "heading": "2D Convolution Theorem",
                        "text": "Circular convolution in the spatial domain corresponds to simple element-by-element point multiplication in the frequency domain: <b>$f(x, y) \\circledast h(x, y) \\iff F(u, v) \\cdot H(u, v)$</b>. This forms the foundation of fast spatial filtering in image processing."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - II: IMAGE ENHANCEMENT & SEGMENTATION TECHNIQUES",
        "syllabus": "Spatial domain enhancement (Histogram Processing, Smoothing and Sharpening spatial filters), Frequency domain filtering (Butterworth, Gaussian LPF/HPF), Image Segmentation (Point, Line, Edge detection, Sobel, Laplacian, Thresholding: Otsu, Region growing, Splitting & Merging).",
        "two_markers": [
            {
                "q": "What is Histogram Equalization and why is it considered a global enhancement technique?",
                "ans": "<b>Histogram Equalization</b> is a spatial domain contrast enhancement transformation that flattens the image histogram into a uniform probability distribution across the dynamic range using the Cumulative Distribution Function (CDF): $s_k = T(r_k) = (L - 1) \\sum_{j=0}^k p_r(r_j)$. It is considered <b>global</b> because the transformation map is computed from statistical properties of the entire image and applied uniformly to every pixel."
            },
            {
                "q": "Why is Median Filtering preferred over Mean Filtering for removing Salt-and-Pepper noise?",
                "ans": "Mean filtering replaces each central pixel with the arithmetic average of its neighborhood, causing impulse spike values (0 or 255) to bleed into adjacent pixels and causing severe edge blurring. <b>Median filtering</b> is a non-linear order-statistic filter that replaces the pixel with the statistical median of ranked neighborhood values, completely discarding extreme outlier noise spikes while preserving sharp step edges."
            },
            {
                "q": "Compare the First Derivative (Sobel) and Second Derivative (Laplacian) operators in edge detection.",
                "ans": "<b>First Derivative (Sobel):</b> Computes gradient magnitude $|\\nabla f| = \\sqrt{G_x^2 + G_y^2}$; produces thick, broad edge responses with maximum amplitude centered at the ramp edge and gives edge directional orientation.<br/><b>Second Derivative (Laplacian):</b> Computes scalar $\\nabla^2 f = \\frac{\\partial^2 f}{\\partial x^2} + \\frac{\\partial^2 f}{\\partial y^2}$; isotropic (rotationally invariant) and produces <b>zero-crossings</b> at edge transitions, yielding thinner edges but showing high sensitivity to noise."
            },
            {
                "q": "State the principle behind Otsu's optimum global thresholding method.",
                "ans": "Otsu's thresholding automatically selects the optimum threshold level $k^*$ that maximizes the <b>Between-Class Variance ($\\sigma_B^2$)</b> (or equivalently minimizes within-class variance) between background and foreground pixel classes: $\\sigma_B^2(k) = \\frac{[m_G P_1(k) - m(k)]^2}{P_1(k)[1 - P_1(k)]}$."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the concept of Histogram Equalization. Derive the continuous transformation equation and explain the discrete implementation steps.",
                "sections": [
                    {
                        "heading": "Objective and Continuous Derivation",
                        "text": "Histogram equalization transforms an input image with arbitrary continuous intensity probability density function (PDF) $p_r(r)$ ($0 \\le r \\le 1$) into an enhanced output image with uniform density $p_s(s) = 1$ over $[0, 1]$, maximizing image contrast.",
                        "diagram": """Original Histogram (Low Contrast, Dark)       Equalized Histogram (Uniform, High Contrast)
  pr(r) ^        /\\                             ps(s) ^
        |       /  \\                                  |  ------------------
        |      /    \\                                 |  |                |
        +-----+------+----------> r                   +--+----------------+----------> s
        0           1                                 0                   1"""
                    },
                    {
                        "heading": "Mathematical Formulation using CDF",
                        "text": "From fundamental probability theory, the output variable transformation satisfies:<br/>$p_s(s) ds = p_r(r) dr \\implies p_s(s) = p_r(r) \\left| \\frac{dr}{ds} \\right|$<br/>Setting $p_s(s) = 1$ leads directly to:<br/>$ds = p_r(r) dr \\implies s = T(r) = \\int_{0}^{r} p_w(w) dw$<br/>Thus, the ideal mapping function is precisely the <b>Cumulative Distribution Function (CDF)</b> of the input image intensity."
                    },
                    {
                        "heading": "Discrete Algorithm Implementation",
                        "text": "For a digital image of size $M \\times N$ with $L$ discrete gray levels $[0, L-1]$:<br/>1. <b>Compute Normalized Histogram:</b> $p_r(r_k) = \\frac{n_k}{MN}$, for $k = 0, 1, ..., L-1$, where $n_k$ is the frequency of intensity $r_k$.<br/>2. <b>Compute Cumulative Sum (CDF):</b> $CDF(k) = \\sum_{j=0}^{k} p_r(r_j)$<br/>3. <b>Map and Round Intensities:</b> $s_k = \\text{round}\\left[ (L - 1) \\cdot \\sum_{j=0}^k \\frac{n_j}{MN} \\right]$<br/>4. <b>Replace Original Pixels:</b> Scan each original pixel value $r_k$ and replace with mapped value $s_k$."
                    }
                ]
            },
            {
                "q": "Describe the Region-Based Segmentation approach with specific emphasis on Region Growing and Region Splitting & Merging (Quadtree).",
                "sections": [
                    {
                        "heading": "Region-Based Segmentation Principles",
                        "text": "Unlike edge detection, which seeks local intensity discontinuities, region-based segmentation groups adjacent pixels into coherent connected regions $R_1, R_2, ..., R_n$ satisfying completeness ($\\bigcup R_i = R$), mutual exclusivity ($R_i \\cap R_j = \\emptyset$), and homogeneity criteria ($P(R_i) = \\text{TRUE}$ and $P(R_i \\cup R_j) = \\text{FALSE}$)."
                    },
                    {
                        "heading": "1. Region Growing Algorithm",
                        "text": "• <i>Step 1:</i> Select initial 'seed pixels' based on user input, peak histogram clusters, or high-intensity local centers.<br/>• <i>Step 2:</i> Inspect neighboring pixels of each seed.<br/>• <i>Step 3:</i> If neighbor satisfies similarity predicate $|f(x, y) - f(\\text{seed})| \\le T$, append neighbor to the growing region.<br/>• <i>Step 4:</i> Update seed reference or compute running region average; repeat until no more pixels qualify.",
                        "diagram": """   Seed Point               Iterative Growth              Segmented Region
   [ .  .  . ]               [ .  X  . ]                    [ X  X  X ]
   [ . [S] . ]   =======>    [ X  X  X ]      =======>      [ X  X  X ]
   [ .  .  . ]               [ .  X  . ]                    [ X  X  X ]"""
                    },
                    {
                        "heading": "2. Region Splitting & Merging (Quadtree Representation)",
                        "text": "When initial seeds are unknown, the image is partitioned iteratively using a Quadtree structure:<br/>• <b>Split Step:</b> If the homogeneity predicate $P(R) = \\text{FALSE}$ for region $R$, split $R$ into 4 equal quadrant sub-regions ($R_1, R_2, R_3, R_4$). Repeat recursively until all sub-blocks are homogeneous.<br/>• <b>Merge Step:</b> Check adjacent sub-blocks. If $P(R_j \\cup R_k) = \\text{TRUE}$, merge adjacent blocks into a single consolidated region.",
                        "diagram": """Image Space Quadrants:                      Quadtree Data Structure:
+----------+----------+                                   R (Root)
|   R1     |    R2    |                               /   |   \\   \\
+----------+----+-----+                            R1    R2   R3   R4
|   R3     | R41| R42 |                                       / | \\ \\
|          +----+-----+                                    R41 R42 R43 R44
|          | R43| R44 |
+----------+----+-----+"""
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - III: IMAGE COMPRESSION MODELS & CODING STANDARDS",
        "syllabus": "Coding redundancy, Spatial and temporal redundancy, Irrelevant information, Lossless vs Lossy compression, Huffman coding, Arithmetic coding, LZW coding, Run Length Coding, Bit-plane coding, Transform coding, JPEG standard architecture.",
        "two_markers": [
            {
                "q": "What are the three fundamental data redundancies exploited in image compression?",
                "ans": "1. <b>Coding Redundancy:</b> Present when standard fixed-length codewords (e.g., 8-bit ASCII) allocate more bits than necessary; mitigated by assigning shorter variable-length codes to frequently occurring symbols (Huffman/Arithmetic coding).<br/>2. <b>Spatial / Interpixel Redundancy:</b> High statistical correlation among spatially neighboring pixels; eliminated via predictive coding (DPCM) or 2D transforms (DCT/DWT).<br/>3. <b>Psycho-visual Redundancy:</b> Information imperceptible to the human visual system (HVS) (e.g., fine high-frequency color variations); eliminated by lossy quantization."
            },
            {
                "q": "State the Kraft-McMillan inequality condition for uniquely decodable prefix codes.",
                "ans": "For an alphabet of $N$ symbols with codeword lengths $l_1, l_2, ..., l_N$ over code alphabet of radix $D$ (where $D=2$ for binary), a uniquely decodable instantaneous prefix code exists if and only if: <b>$\\sum_{i=1}^N D^{-l_i} \\le 1$</b>."
            },
            {
                "q": "Explain the role of the Quantization Table in the baseline JPEG compression standard.",
                "ans": "In baseline JPEG, after dividing an image into $8 \\times 8$ blocks and computing the 2D-DCT, the 64 DCT coefficients are divided element-by-element by an $8 \\times 8$ <b>Quantization Matrix ($Q_{u,v}$)</b> and rounded: $F_Q(u, v) = \\text{round}(F(u, v) / Q(u, v))$. This intentionally zeros out insignificant high-frequency coefficients where human vision is insensitive, driving lossy compression."
            },
            {
                "q": "Define Compression Ratio (CR) and Relative Data Redundancy ($R_D$).",
                "ans": "<b>Compression Ratio:</b> $C_R = \\frac{b}{b'}$, where $b$ is the number of bits in the original uncompressed image and $b'$ is the number of bits in the compressed image.<br/><b>Relative Data Redundancy:</b> $R_D = 1 - \\frac{1}{C_R}$. If $C_R = 10$, then $R_D = 0.90$ (90% redundant data removed)."
            }
        ],
        "five_markers": [
            {
                "q": "Construct a Huffman Code for a given set of source symbols and prove that it yields an optimal prefix code.",
                "sections": [
                    {
                        "heading": "Huffman Coding Algorithm Principles",
                        "text": "Huffman coding is an optimal variable-length lossless source coding technique. It assigns short binary codewords to high-probability symbols and longer codewords to rare symbols, satisfying the prefix rule (no codeword is a prefix of another)."
                    },
                    {
                        "heading": "Step-by-Step Construction Example",
                        "text": "Consider a source alphabet $S = \\{a_1, a_2, a_3, a_4, a_5, a_6\\}$ with probabilities: $P(a_1)=0.4, P(a_2)=0.2, P(a_3)=0.15, P(a_4)=0.1, P(a_5)=0.1, P(a_6)=0.05$.",
                        "diagram": """Symbol   Prob      Reduction 1   Reduction 2   Reduction 3   Reduction 4   Codeword   Length
  a1     0.4 ----> 0.4 --------> 0.4 --------> 0.4 --------> 0.6 [0]       1          1
  a2     0.2 ----> 0.2 --------> 0.2 --------> 0.35 [0] ---> 0.4 [1]       01         2
  a3     0.15 ---> 0.15 -------> 0.25 [0] ---> 0.25 [1]                    000        3
  a4     0.1 ----> 0.15 [0] ---> 0.15 [1]                                  0010       4
  a5     0.1 ----> 0.10 [1]                                                00110      5
  a6     0.05 -+                                                           00111      5
  (Sum)  1.00"""
                    },
                    {
                        "heading": "Average Length, Entropy & Coding Efficiency",
                        "text": "1. <b>Source Entropy ($H$):</b> $H(S) = -\\sum_{i=1}^6 P(a_i) \\log_2 P(a_i) \\approx 2.1435\\text{ bits/symbol}$<br/>2. <b>Average Codeword Length ($L_{avg}$):</b><br/>$L_{avg} = \\sum_{i=1}^6 P(a_i) l_i = (0.4\\times 1) + (0.2\\times 2) + (0.15\\times 3) + (0.1\\times 4) + (0.1\\times 5) + (0.05\\times 5) = 2.4\\text{ bits/symbol}$<br/>3. <b>Coding Efficiency ($\\eta$):</b> $\\eta = \\frac{H(S)}{L_{avg}} = \\frac{2.1435}{2.40} = 89.31\\%$, proving near-ideal approach to the theoretical Shannon limit."
                    }
                ]
            },
            {
                "q": "Explain the architectural steps of the Baseline JPEG Compression Standard with a complete block schematic.",
                "sections": [
                    {
                        "heading": "Baseline JPEG Compression Architecture",
                        "text": "The ISO/IEC JPEG baseline standard is an efficient lossy transform-based coding system designed for continuous-tone still images.",
                        "diagram": """ [Raw Image] ---> [Color Space Conversion] ---> [8x8 Block Partition]
                                                        |
                                                        v
                                                 [Forward 2D-DCT]
                                                        |
                                                        v
                                           [Quantization (Quant Matrix Q)]  <--- Lossy Stage!
                                                        |
                                                        v
                                             [Zig-Zag Scan Reordering]
                                                        |
                                          +-------------+-------------+
                                          |                           |
                                    [DC Differential]           [AC Run-Length]
                                    [Predictive Coding]         [Zero Run Encoding]
                                          |                           |
                                          +-------------+-------------+
                                                        |
                                                        v
                                            [Entropy Coding (Huffman)] ---> [JPEG Compressed File]"""
                    },
                    {
                        "heading": "Operational Pipeline Steps",
                        "text": "1. <b>Color Conversion & Subsampling:</b> Input RGB image is converted to $YC_bC_r$ luminance-chrominance space. Chrominance components are subsampled (4:2:0) because the human eye is less sensitive to spatial color variations.<br/>2. <b>8x8 Block 2D-DCT:</b> The image is segmented into non-overlapping $8 \\times 8$ blocks. The 2D-DCT converts 64 spatial domain pixels into 64 frequency coefficients ($1$ DC coefficient at $(0,0)$ and $63$ AC coefficients).<br/>3. <b>Uniform Quantization:</b> Each coefficient is divided by corresponding value in psychological quantization table and rounded to nearest integer, discarding imperceptible high frequencies.<br/>4. <b>Zig-Zag Scanning:</b> The $8 \\times 8$ matrix is traversed along a diagonal zig-zag path, ordering coefficients from lowest frequency to highest, grouping trailing zeros into long runs.<br/>5. <b>Entropy Encoding:</b> DC differences and (Run, Size) AC pairs are compressed with pre-calibrated Huffman tables."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - IV: BASIC STEPS OF VIDEO PROCESSING & SAMPLING",
        "syllabus": "Analog vs Digital Video, Time-varying image formation models (3D motion models, Geometric image formation, Photometric image formation), Sampling of video signals, 2D/3D filtering operations in video.",
        "two_markers": [
            {
                "q": "What is the difference between Interlaced and Progressive video scanning formats?",
                "ans": "• <b>Progressive Scanning (e.g., 1080p):</b> Scans and displays all horizontal scan lines of the frame sequentially from top to bottom in a single vertical refresh cycle (e.g., 60 whole frames/s), delivering maximum clarity for motion.<br/>• <b>Interlaced Scanning (e.g., 1080i):</b> Splits each frame into two successive half-fields: <i>Odd Field</i> (lines 1, 3, 5...) followed by <i>Even Field</i> (lines 2, 4, 6...); halves transmission bandwidth at the expense of comb artifacts during fast motion."
            },
            {
                "q": "State the Nyquist sampling criterion for time-varying video signals in spatio-temporal domain.",
                "ans": "To avoid spatial aliasing (Moiré patterns) and temporal aliasing (wagon-wheel illusion), the spatio-temporal sampling frequencies must satisfy: $f_{sx} \\ge 2 f_{x,max}$, $f_{sy} \\ge 2 f_{y,max}$, and $f_{st} \\ge 2 f_{t,max}$, where $f_{x,max}, f_{y,max}$ are maximum horizontal/vertical spatial frequencies and $f_{t,max}$ is temporal bandwidth."
            },
            {
                "q": "What is meant by Photometric Image Formation in video processing?",
                "ans": "Photometric image formation models the relationship between 3D scene surface reflectance, light source illumination, viewing geometry, and the actual pixel irradiance measured by the camera sensor, typically modeled using the <b>Lambertian reflection model</b>: $I(x, y) = \\rho(X, Y, Z) \\cdot (\\vec{N} \\cdot \\vec{L})$, where $\\rho$ is surface albedo, $\\vec{N}$ is surface normal, and $\\vec{L}$ is unit light vector."
            },
            {
                "q": "Explain the purpose of Spatio-Temporal Filtering in video processing.",
                "ans": "Spatio-temporal filtering operates simultaneously across spatial coordinates $(x, y)$ and the temporal frame axis $t$. It is used for video de-noising, temporal frame rate conversion (up-conversion), frame de-interlacing, and separating luminance from chrominance in analog composite signals."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the 3D Motion Models and Geometric Image Formation mechanisms in time-varying video sequences.",
                "sections": [
                    {
                        "heading": "Pinhole Camera Geometric Projection Model",
                        "text": "Geometric image formation describes the mathematical mapping from a 3D real-world point $\\mathbf{P} = [X, Y, Z]^T$ to its corresponding 2D projection on the camera image plane $\\mathbf{p} = [x, y]^T$ using prospective projection through a focal center at origin.",
                        "diagram": """   3D World Scene                       Pinhole (Origin)               Image Plane (z = -F)
       P(X, Y, Z)                             (0, 0, 0)
          *                                      |
           \\                                     |
            \\                                    |                        * p(x, y)
             \\                                   |                       /
              \\----------------------------------+----------------------/
                                            <---- F ---->"""
                    },
                    {
                        "heading": "Perspective vs. Orthographic Projection",
                        "text": "• <b>Perspective Projection:</b> Coordinates follow similar triangles:<br/>$$x = F \\frac{X}{Z}, \\quad y = F \\frac{Y}{Z}$$<br/>where $F$ is focal length. Scale is inversely proportional to depth $Z$.<br/>• <b>Orthographic Projection (Affordable approximation when $\\Delta Z \\ll Z_0$):</b><br/>$$x = s X, \\quad y = s Y \\quad (s = F/Z_0 = \\text{constant})$$"
                    },
                    {
                        "heading": "3D Rigid Body Motion Equations",
                        "text": "A moving object in 3D space undergoes translation $\\mathbf{T} = [T_x, T_y, T_z]^T$ and rotation $\\boldsymbol{\\Omega} = [\\omega_x, \\omega_y, \\omega_z]^T$ around the camera axis. The velocity of a scene point is given by:<br/>$$\\mathbf{V} = \\frac{d\\mathbf{P}}{dt} = \\mathbf{T} + \\boldsymbol{\\Omega} \\times \\mathbf{P}$$<br/>Differentiating perspective projection equations yields the 2D projected velocity vector field (Optical Flow field) on the camera sensor:<br/>$$v_x = \\frac{T_x - x T_z}{Z} - \\omega_x x y + \\omega_y (1 + x^2) - \\omega_z y$$<br/>$$v_y = \\frac{T_y - y T_z}{Z} - \\omega_x (1 + y^2) + \\omega_y x y + \\omega_z x$$"
                    }
                ]
            },
            {
                "q": "Describe the Video Sampling Lattice structures and discuss 2D and 3D spatio-temporal filtering operations.",
                "sections": [
                    {
                        "heading": "Sampling Lattices in Video",
                        "text": "Video signals are continuous 3D functions $f(x, y, t)$. Sampling discretizes space and time onto regular geometric lattices:<br/>1. <b>Simple Cubic Lattice:</b> Samples aligned uniformly along orthogonal $x, y, t$ axes.<br/>2. <b>Body-Centered Cubic (Interlaced) Lattice:</b> Consecutive temporal frames shift spatial sampling positions by half the vertical sampling pitch ($y_0 / 2$), reducing required transmission bandwidth by 50% while maintaining vertical resolution.",
                        "diagram": """Frame t (Odd Lines):           Frame t+1 (Even Lines):         Composite Interlaced Grid:
  *   *   *   *                  .   .   .   .                  *   *   *   * (t)
  .   .   .   .                  *   *   *   *                  *   *   *   * (t+1)
  *   *   *   *                  .   .   .   .                  *   *   *   * (t)
  .   .   .   .                  *   *   *   *                  *   *   *   * (t+1)"""
                    },
                    {
                        "heading": "Spatio-Temporal Video Filtering",
                        "text": "Video filtering operations operate across spatial and temporal dimensions:<br/>• <b>2D Spatial Filtering:</b> Applied to individual frames independently for noise smoothing or edge sharpening without cross-frame temporal memory.<br/>• <b>Motion-Compensated Temporal Filtering (MCTF):</b> Tracks pixel trajectories across frames $t-1, t, t+1$ using motion vectors before applying low-pass filtering along motion trajectories, eliminating random sensor noise without causing ghosting or motion blur."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - V: 2-D MOTION ESTIMATION & VIDEO CODING",
        "syllabus": "Optical Flow equations, Horn-Schunck formulation, Pixel-based vs Feature-based motion estimation, Block Matching Algorithm (BMA: Full Search, 3-Step Search), Mesh-based motion estimation, Transform coding in video, Predictive coding (I, P, B frames).",
        "two_markers": [
            {
                "q": "State the Optical Flow Brightness Constancy Constraint Equation and identify its inherent limitation.",
                "ans": "The brightness constancy assumption states that the irradiance of a physical point remains constant along its 2D motion trajectory: $I(x + dx, y + dy, t + dt) = I(x, y, t)$. Expanding via first-order Taylor series yields: <b>$I_x u + I_y v + I_t = 0$</b> (or $\\nabla I \\cdot \\vec{v} + I_t = 0$).<br/><b>Limitation:</b> This single scalar equation contains two unknown velocity components $(u, v)$—a fundamental under-determined problem known as the <b>Aperture Problem</b>."
            },
            {
                "q": "What is the difference between I-Frames, P-Frames, and B-Frames in video compression?",
                "ans": "• <b>I-Frame (Intra-coded):</b> Coded independently of other frames using spatial JPEG-like DCT compression; acts as a random access sync point.<br/>• <b>P-Frame (Predictive-coded):</b> Encoded using forward motion compensation predicted from the preceding I or P anchor frame.<br/>• <b>B-Frame (Bi-directional predictive-coded):</b> Interpolated from both preceding and succeeding reference frames, providing highest compression efficiency."
            },
            {
                "q": "List the three standard matching criteria used in Block Matching Algorithms (BMA).",
                "ans": "1. <b>Mean Absolute Difference (MAD) / Sum of Absolute Differences (SAD):</b> $\\text{MAD}(d_x, d_y) = \\frac{1}{N^2}\\sum_{m=1}^N \\sum_{n=1}^N |I_t(m, n) - I_{t-1}(m+d_x, n+d_y)|$ (preferred in hardware due to no multiplications).<br/>2. <b>Mean Squared Error (MSE):</b> Uses squared difference terms.<br/>3. <b>Cross-Correlation Function (CCF):</b> Computes normalized cross-correlation (maximum indicates match)."
            },
            {
                "q": "Why is Three-Step Search (TSS) widely preferred over Exhaustive Full Search in real-time video encoders?",
                "ans": "Exhaustive Full Search tests every possible candidate displacement within a search window $[-p, +p]$, requiring $(2p + 1)^2$ search locations per block (e.g., 225 checks for $p=7$). <b>Three-Step Search (TSS)</b> uses a coarse-to-fine step-halving heuristic that checks only <b>25 candidate points</b> ($9 + 8 + 8$), achieving an ~89% reduction in computational latency with minimal loss in motion accuracy."
            }
        ],
        "five_markers": [
            {
                "q": "Derive the Optical Flow Constraint Equation and explain how the Horn-Schunck and Lucas-Kanade methods solve the Aperture Problem.",
                "sections": [
                    {
                        "heading": "Derivation of Optical Flow Equation",
                        "text": "Let $I(x, y, t)$ denote the image intensity at point $(x, y)$ at time $t$. Under the <b>Brightness Constancy Assumption</b>, the intensity of a moving point remains constant over an infinitesimal time displacement $dt$:<br/>$I(x + dx, y + dy, t + dt) = I(x, y, t)$<br/>Taking the first-order Taylor expansion about $(x, y, t)$:<br/>$I(x, y, t) + \\frac{\\partial I}{\\partial x} dx + \\frac{\\partial I}{\\partial y} dy + \\frac{\\partial I}{\\partial t} dt + \\text{H.O.T.} = I(x, y, t)$<br/>Subtracting $I(x, y, t)$, dividing by $dt$, and letting $dt \\to 0$ gives:<br/><b>$$I_x u + I_y v + I_t = 0 \\quad \\text{or} \\quad \\nabla I^T \\mathbf{v} + I_t = 0$$</b><br/>where $I_x = \\frac{\\partial I}{\\partial x}, I_y = \\frac{\\partial I}{\\partial y}, I_t = \\frac{\\partial I}{\\partial t}$ are image spatio-temporal gradients, and $u = \\frac{dx}{dt}, v = \\frac{dy}{dt}$ are the unknown horizontal and vertical optical flow velocity components."
                    },
                    {
                        "heading": "The Aperture Problem Explained",
                        "text": "The optical flow equation represents a single linear constraint with two unknowns ($u$ and $v$). Hence, only the velocity component parallel to the spatial gradient (normal flow $v_n$) can be determined locally. Motion parallel to edges remains completely invisible through a local aperture.",
                        "diagram": """   Apparent Motion through Small Aperture:
          /----------------/
         /   Edge Line    /     Only normal component v_n can be measured!
        /        ^       /      Parallel component v_t is completely ambiguous.
       /       v_n|     /
      /-----------+----/"""
                    },
                    {
                        "heading": "Solutions: Horn-Schunck vs. Lucas-Kanade",
                        "text": "• <b>Horn-Schunck Method (Global Optimization):</b> Introduces a global smoothness constraint minimizing an energy functional across the entire image:<br/>$$E = \\iint \\left[ (I_x u + I_y v + I_t)^2 + \\alpha^2 (\\|\\nabla u\\|^2 + \\|\\nabla v\\|^2) \\right] dx dy$$<br/>Solved iteratively using Gauss-Seidel relaxation.<br/>• <b>Lucas-Kanade Method (Local Least Squares):</b> Assumes motion $(u, v)$ is constant within a small local $W \\times W$ window (e.g., $5 \\times 5$). For $n$ pixels, this yields an overdetermined system $A \\mathbf{v} = \\mathbf{b}$ solved via pseudo-inverse:<br/>$$\\begin{bmatrix} u \\\\ v \\end{bmatrix} = (A^T A)^{-1} A^T \\mathbf{b} = \\begin{bmatrix} \\sum I_x^2 & \\sum I_x I_y \\\\ \\sum I_x I_y & \\sum I_y^2 \\end{bmatrix}^{-1} \\begin{bmatrix} -\\sum I_x I_t \\\\ -\\sum I_y I_t \\end{bmatrix}$$"
                    }
                ]
            },
            {
                "q": "Explain the Block Matching Algorithm (BMA) for motion estimation. Compare Exhaustive Search and Three-Step Search (TSS) with diagrams.",
                "sections": [
                    {
                        "heading": "Block Matching Concept",
                        "text": "Block matching is the motion estimation standard used across MPEG and H.26x video coding architectures. The current frame ($t$) is partitioned into non-overlapping macroblocks of size $N \\times N$ (typically $16 \\times 16$). For each block, the encoder searches an anchor frame ($t-1$) within a designated search window $[-p, +p]$ to locate the candidate block that minimizes matching distortion (SAD/MAD). The relative displacement vector $(\\hat{d}_x, \\hat{d}_y)$ is transmitted as the <b>Motion Vector (MV)</b>.",
                        "diagram": """Anchor Frame (t-1):                             Current Frame (t):
+-------------------------------+              +-------------------------------+
|    Search Window [-p, +p]     |              |                               |
|   +-----------------------+   |              |         Macroblock            |
|   |   Best Matched Block  |   |   =======>   |        (16 x 16 Pixels)       |
|   |       [ * ]           |   |   (Motion    |            [ * ]              |
|   +-----------------------+   |    Vector)   |                               |
+-------------------------------+              +-------------------------------+"""
                    },
                    {
                        "heading": "1. Exhaustive (Full) Search Algorithm",
                        "text": "Evaluates matching error at every single possible integer pixel location inside the search window. For search range $p$, total checked locations per block is $(2p + 1)^2$. While guaranteed to find the globally optimal match, computational cost is prohibitive for real-time mobile encoding."
                    },
                    {
                        "heading": "2. Three-Step Search (TSS) Algorithm",
                        "text": "TSS employs a progressively narrowing search grid:<br/>• <b>Step 1:</b> Set step size $S = 4$ (for $p=7$). Test the central location $(0,0)$ and 8 surrounding points located at distance $S$. Identify the point yielding minimum SAD.<br/>• <b>Step 2:</b> Make the minimum point from Step 1 the new center. Halve step size: $S = S/2 = 2$. Evaluate 8 points at new distance $S$.<br/>• <b>Step 3:</b> Halve step size to $S = 1$. Evaluate 8 neighbor locations. The point of minimum distortion is the final motion vector.",
                        "diagram": """Three-Step Search Progression (p = 7):
  1 . . . 1 . . . 1      (Step 1: Distance = 4, tests 9 points '1')
  . . . . . . . . .
  . . 2 . 2 . 2 . .      (Step 2: Distance = 2, tests 8 points '2' around best '1')
  . . . 3 3 3 . . .      (Step 3: Distance = 1, tests 8 points '3' around best '2')
  1 . 2 3[*]3 2 . 1  <-- [*] Final Best Motion Vector Match
  . . . 3 3 3 . . .
  . . 2 . 2 . 2 . .
  . . . . . . . . .
  1 . . . 1 . . . 1"""
                    }
                ]
            }
        ]
    }
]

pdf_path = os.path.join("generated_pdfs", "JNTUGV_DIVP_R23_Complete_Exam_Guide.pdf")
build_subject_pdf(pdf_path, "Digital Image and Video Processing", "R2341042", divp_data)
