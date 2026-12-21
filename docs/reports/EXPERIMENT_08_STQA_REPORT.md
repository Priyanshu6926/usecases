================================================================================
K J SOMAIYA SCHOOL OF ENGINEERING
SOMAIYA VIDYAVIHAR UNIVERSITY
Department of Information Technology | SEM-VII | STQA (2026-27)
Course Code: KJSSE/IT/LYBTECH /SEM-VII/STQA/2026-27
================================================================================

Batch: A2                Roll No.: 16010423075                Experiment No.: 08
Title: Case Study on SQA Models (Software TQM & Six Sigma)

________________________________________________________________________________
Aim: A case study on Software Quality Models.
________________________________________________________________________________
Resources needed: Internet, IEEE / ISO Quality Standards Literature, Industry Whitepapers.
________________________________________________________________________________

================================================================================
1. THEORY & CONCEPTS
================================================================================

Software Quality:
In layman's terms, quality refers to measurable characteristics such as correctness, 
maintainability, portability, testability, usability, reliability, efficiency, 
integrity, reusability, and interoperability.

In technical and formal engineering terms:
- IEEE Definition (IEEE 610.12): "The degree to which a system, component, or process 
  meets specified requirements and customer or user expectations."
- Conformance to specifications: Meeting explicit functional and non-functional requirements.
- Fitness for use: Satisfying end-user needs and operating reliably in the production environment.

Two Complementary Views of Quality:
--------------------------------------------------------------------------------
1. Product Quality:
   - Focuses directly on the deliverable end-product (artifacts, binaries, web interfaces, APIs).
   - Measured through dynamic and static testing, defect density, response latency, 
     test coverage, usability heuristics, and compliance with specifications.
   - Example: Ensuring our HeatAware AI platform responds in 1.51 ms with zero errors under load.

2. Process Quality:
   - Focuses on the developmental lifecycle, workflows, organizational practices, 
     and operational maturity used to build the software.
   - Premise: High process maturity directly produces high-quality products. If intermediate 
     phases (requirements engineering, architectural design, unit verification, peer review) 
     adhere to disciplined quality gates, defect injection rates decline sharply.
   - Example: Implementing gated CI/CD pipelines, code reviews, AST mutation testing, 
     and static security scanning before staging releases.

Software Quality Models:
--------------------------------------------------------------------------------
A software quality model is a structured representation of the characteristics, 
metrics, and attributes that define and govern software quality. The primary goal 
of quality models is to achieve superior product quality factors while balancing cost, 
schedule, and operational performance.

The two preeminent software quality management paradigms studied in this case study are:
1. Software Total Quality Management (Software TQM)
2. Six Sigma in Software Engineering


================================================================================
2. CASE STUDY: GOALS, IMPORTANCE, & COMPARATIVE ANALYSIS
================================================================================

--------------------------------------------------------------------------------
2.2 Goals of Software Quality Assurance (SQA)
--------------------------------------------------------------------------------
Software Quality Assurance is a planned, systematic pattern of all actions necessary 
to provide adequate confidence that an item or product conforms to established 
technical requirements.

The core goals of an effective SQA framework include:

1. Defect Prevention over Defect Detection:
   - Shifting quality activities leftward into requirements analysis and architecture, 
     preventing defects from being introduced rather than merely discovering bugs in late stages.

2. Verification and Validation (V&V) Assurance:
   - Ensuring the software complies with technical specifications (Verification: "Are we 
     building the product right?") and fulfills actual user needs (Validation: "Are we 
     building the right product?").

3. Process Standardization and Continuous Improvement:
   - Establishing consistent development guidelines, coding standards, test plans, 
     and retrospectives (e.g., Deming's PDCA loop).

4. Risk Mitigation & Cost Optimization:
   - Minimizing the Cost of Quality (CoQ) by eradicating defects in early SDLC phases, 
     where fixing a bug costs 10x to 100x less than post-release field remediation.

5. Compliance and Traceability:
   - Adhering to international industry standards (ISO/IEC 25010, IEEE 829, CMMI) and 
     ensuring full bidirectional traceability from user stories down to unit test assertions.

6. Stakeholder Satisfaction:
   - Delivering stable, robust, performant, and secure systems that build customer trust.


--------------------------------------------------------------------------------
2.2 Importance of Quality Models & Standards
--------------------------------------------------------------------------------
Without formal quality models, software development suffers from ad-hoc processes, 
unpredictable defect rates, ballooning maintenance costs, and missed delivery schedules.

Quality models and standards provide:
1. A Common Vocabulary: Unifies vocabulary across engineering, QA, management, and clients.
2. Objective Benchmarks: Establishes quantitative metrics (e.g., Defect Removal Efficiency (DRE), 
   Defects Per Million Opportunities (DPMO), Cyclomatic Complexity) rather than subjective opinions.
3. Process Predictability: Standardizes stages so delivery dates, throughput, and costs 
   are statistically predictable.
4. Competitive & Regulatory Advantage: Industry certifications (e.g., ISO 9001, CMMI Level 5, 
   Six Sigma Black Belt governance) are mandatory requirements for government and enterprise contracts.
5. Customer Confidence: Assures clients that products are engineered under rigorous quality gates.


--------------------------------------------------------------------------------
2.3 SQA Models Comparative Analysis: TQM vs. Six Sigma
--------------------------------------------------------------------------------

+----------------------+-----------------------------------------+-----------------------------------------+
| Comparison Parameter | Software Total Quality Management (TQM) | Six Sigma for Software Engineering      |
+----------------------+-----------------------------------------+-----------------------------------------+
| a) Origins & History | • Emerged in the 1950s–1980s by W.      | • Formulated at Motorola in 1986 by     |
|                      |   Edwards Deming, Joseph Juran, and     |   engineer Bill Smith; popularized by   |
|                      |   Armand Feigenbaum in post-war Japan.  |   Jack Welch at General Electric (GE).  |
|                      | • Adapted to software in late 1980s     | • Adapted to software engineering in    |
|                      |   to foster continuous improvement.     |   the late 1990s and early 2000s.       |
+----------------------+-----------------------------------------+-----------------------------------------+
| b) Core Principles & | • Holistic, company-wide culture.       | • Rigorous statistical process control. |
|    Characteristics   | • Customer-centric quality definition.  | • Goal: 99.99966% defect-free output    |
|                      | • Total employee involvement across all |   (≤ 3.4 Defects Per Million            |
|                      |   levels (developers, QA, leadership).  |   Opportunities - DPMO).                |
|                      | • Continuous incremental improvement    | • Focuses on reducing process variance  |
|                      |   (Kaizen philosophy).                  |   and eliminating root-cause defects.   |
|                      | • Process-oriented; proactive focus.    | • Hierarchical certification belts      |
|                      |                                         |   (Green, Black, Master Black Belts).   |
+----------------------+-----------------------------------------+-----------------------------------------+
| c) Methodology &     | • PDCA Cycle (Plan-Do-Check-Act):       | • DMAIC (For existing processes):       |
|    Frameworks        |   1. Plan: Identify quality goals,      |   - Define: Business case & CTQ metrics |
|                      |      standards, and root causes.        |   - Measure: Current baseline metrics   |
|                      |   2. Do: Implement changes on small     |   - Analyze: Root causes of variation   |
|                      |      scale (pilot tests, code reviews). |   - Improve: Formulate and verify fixes |
|                      |   3. Check: Audit results, verify       |   - Control: Standardize & sustain      |
|                      |      defect rates against baseline.     |                                         |
|                      |   4. Act: Standardize successful        | • DMADV (For new processes / DFSS):     |
|                      |      process or iterate cycle.          |   - Define, Measure, Analyze, Design,   |
|                      |                                         |     Verify.                             |
+----------------------+-----------------------------------------+-----------------------------------------+
| d) Advantages        | • Fosters a shared culture of quality.  | • Highly quantitative & data-driven.    |
|                      | • Broad employee empowerment and morale.| • Drastic reduction in defect rates.    |
|                      | • Long-term sustained customer trust.   | • Measurable cost savings and ROI.      |
|                      | • Highly adaptable to Agile & DevOps.   | • Eliminates guesswork via statistics.  |
+----------------------+-----------------------------------------+-----------------------------------------+
| e) Disadvantages     | • Qualitative; lacks strict statistical | • Heavy statistical overhead.           |
|                      |   thresholds and exact formulas.        | • Can be bureaucratic and slow for      |
|                      | • Slow cultural shift; takes years to   |   rapidly evolving startup codebases.   |
|                      |   mature across an organization.        | • Requires expensive belt certifications|
|                      | • Risk of vague commitment without      | • Software code is creative/iterative,  |
|                      |   measurable milestone tracking.        |   unlike repetitive manufacturing lines.|
+----------------------+-----------------------------------------+-----------------------------------------+
| f) Industry Use &    | • Toyota Motor Corporation              | • Motorola (Telecommunications systems) |
|    Case Examples     | • IBM Software Labs (Process TQM)       | • General Electric (Industrial software)|
|                      | • Infosys & Tata Consultancy Services   | • Wipro Technologies (Six Sigma CMMI-5) |
|                      | • Philips Healthcare (Software TQM)     | • Amazon & Raytheon (Mission-critical)  |
+----------------------+-----------------------------------------+-----------------------------------------+


--------------------------------------------------------------------------------
2.4 Practical Case Study Integration: HeatAware AI Platform Quality Architecture
--------------------------------------------------------------------------------
To contextualize this theoretical case study into practical engineering practice, 
our repository (`usecases` - HeatAware AI) reflects both TQM and Six Sigma philosophies:

1. TQM in HeatAware AI:
   - Continuous Improvement (PDCA): Iterative refinement of our NOAA Heat Index calculations 
     and risk classification matrix across multiple verification phases.
   - Total Quality Culture: Ensuring every component—from client-side responsive HTML5/CSS3 
     semantics to backend FastAPI schemas—follows strict quality and accessibility standards 
     (Google Lighthouse 100/100 Accessibility score).

2. Six Sigma Quality Control in HeatAware AI:
   - Zero-Defect Tolerance via AST Mutation Testing: Emulated Six Sigma's relentless defect 
     elimination by testing 101 code mutations with our custom AST engine (`mutation_runner.py`), 
     achieving 0 surviving mutants (100% Mutation Score).
   - Defect Rate & Performance Telemetry (JMeter Load Benchmarks): Under simulated multi-worker 
     emergency loads (350 HTTP samples), our web application demonstrated 0.00% error rate 
     and 1.51 ms average latency, adhering to Six Sigma process capability standards.
   - Input Hardening & Sanitization: Defensive coding and Pydantic boundary validation rejecting 
     all out-of-bounds inputs, SQL injection attempts, and XSS attack vectors.


================================================================================
3. LAB MANUAL QUESTION & DETAILED ANSWER
================================================================================

QUESTION:
What is the difference between quality management and project management? 
List the various activities under both.

ANSWER:

Fundamental Difference:
--------------------------------------------------------------------------------
• Project Management (PM) is focused on the SUCCESSFUL EXECUTION of the project within 
  defined operational constraints: Scope, Time, and Budget. PM answers: 
  "Are we delivering the agreed deliverables within the allocated deadline and cost?"

• Quality Management (QM) is focused on the FITNESS, EXCELLENCE, AND CONFORMANCE of the 
  deliverables and the underlying development processes. QM answers: 
  "Do the deliverables meet established customer standards, operate reliably, and adhere 
   to engineering best practices?"

Key Comparative Parameters:
--------------------------------------------------------------------------------
1. Primary Objective:
   - Project Management: Schedule adherence, budget control, and scope completion.
   - Quality Management: Defect minimization, customer satisfaction, and process compliance.

2. Scope of Influence:
   - Project Management: Finite lifecycle (starts at project initiation and ends at delivery).
   - Quality Management: Continuous across the entire organization, extending well into 
     post-delivery maintenance and continuous organizational learning.

3. Metrics Tracked:
   - Project Management: Earned Value (EV), Milestone delivery dates, Cost Variance (CV), 
     Schedule Variance (SV), Resource Burn Rate.
   - Quality Management: Defect Density, Defect Removal Efficiency (DRE), Code Coverage, 
     Mutation Score, Mean Time Between Failures (MTBF), Customer Satisfaction (CSAT).

Activities Under Both Disciplines:
--------------------------------------------------------------------------------

A. Project Management Activities:
   1. Project Planning & Scope Definition: Developing Work Breakdown Structures (WBS) 
      and defining deliverables.
   2. Scheduling & Time Management: Estimating task durations, establishing dependencies, 
      Gantt charts, and Critical Path Method (CPM) tracking.
   3. Cost & Budget Estimation: Allocating capital, calculating expenditure burn rates, 
      and managing resource payrolls.
   4. Resource Management: Assigning developers, QA engineers, infrastructure, and tools.
   5. Risk Management: Identifying project-level schedule and cost risks and building 
      contingency plans.
   6. Stakeholder Communication: Weekly status reporting, client meetings, and executive reviews.
   7. Procurement & Contract Management: Licensing third-party libraries, cloud instances, 
      and vendor contracts.

B. Quality Management Activities:
   1. Quality Planning (QP): Formulating Quality Management Plans, establishing acceptance 
      criteria, defining target metrics, and choosing standards (ISO 25010, IEEE 829).
   2. Quality Assurance (QA - Process Oriented):
      - Performing process audits and code standard reviews.
      - Conducting retrospectives and implementing Kaizen / PDCA improvement loops.
      - Training teams on secure coding guidelines and automated test frameworks.
   3. Quality Control (QC - Product Oriented):
      - Executing Unit, Integration, Regression, and System tests (PyTest).
      - Performing static analysis (SAST) and dynamic security scanning (OWASP ZAP).
      - Executing Mutation Testing to evaluate test case effectiveness (`mutation_runner.py`).
      - Conducting Performance, Stress, and Load Testing (Apache JMeter).
      - Conducting Accessibility and Core Web Vitals audits (Google Lighthouse).
   4. Root Cause Analysis (RCA): Investigating production defects using Ishikawa (Fishbone) 
      diagrams and 5-Whys techniques to prevent recurrences.
   5. Continuous Improvement: Measuring DPMO trends and refining automated CI/CD test gates.


================================================================================
4. OUTCOMES
================================================================================
Upon completing this case study:
1. Understood the critical distinction between Product Quality (end-item fitness) and 
   Process Quality (maturity of development stages), establishing that process rigor 
   is the primary driver of final product excellence.
2. Mastered the core goals and organizational benefits of Software Quality Assurance (SQA) 
   standards and frameworks.
3. Conducted an in-depth comparative analysis between Software Total Quality Management (TQM) 
   and Six Sigma, dissecting their origins, principles, frameworks (PDCA vs. DMAIC/DMADV), 
   strengths, weaknesses, and modern industry applications.
4. Learned how to differentiate Quality Management from Project Management, clearly 
   categorizing the distinct operational activities and metrics under each discipline.
5. Successfully related theoretical SQA models to real-world engineering artifacts in our 
   HeatAware AI platform (e.g., AST mutation testing, JMeter benchmarking, OWASP security audits).


================================================================================
5. CONCLUSION
================================================================================
The case study on Software Quality Models was successfully conducted. Both Software Total 
Quality Management (TQM) and Six Sigma offer proven, structured paradigms for driving software 
excellence: TQM establishes an organization-wide, collaborative culture of continuous customer-centric 
improvement (PDCA), while Six Sigma provides a disciplined, data-driven statistical framework 
(DMAIC) focused on slashing process variation and achieving near-zero defect rates (≤ 3.4 DPMO). 
In modern high-velocity software engineering, leading organizations successfully blend both 
approaches—leveraging TQM to foster cultural quality ownership and applying Six Sigma metrics 
within automated CI/CD pipelines to guarantee mission-critical reliability.


================================================================================
GRADE & EVALUATION
================================================================================

Grade: AA / AB / BB / BC / CC / CD / DD

Signature of Faculty In-Charge: ______________________    Date: ______________


================================================================================
REFERENCES
================================================================================
1. Chauhan, Naresh. *Software Testing: Principles and Practices*, Second Edition, 
   Oxford Higher Education, Oxford University Press, 2014.
2. Perry, William E. *Effective Methods for Software Testing*, Third Edition, 
   John Wiley & Sons, Inc., 2006.
3. Naik, Kshirasagar, and Priyadarshi Tripathy. *Software Testing and Quality Assurance: 
   Theory and Practice*, Wiley Publication, 2008.
4. IEEE Std 610.12-1990, *IEEE Standard Glossary of Software Engineering Terminology*, 
   IEEE Computer Society.
5. ISO/IEC 25010:2011, *Systems and Software Engineering — Systems and Software Quality 
   Requirements and Evaluation (SQuaRE) — System and Software Quality Models*.
================================================================================
