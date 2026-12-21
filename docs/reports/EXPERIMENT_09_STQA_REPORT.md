================================================================================
K J SOMAIYA SCHOOL OF ENGINEERING
SOMAIYA VIDYAVIHAR UNIVERSITY
Department of Information Technology | SEM-VII | STQA (2026-27)
Course Code: KJSSE/IT/LYBTECH /SEM-VII/STQA/2026-27
================================================================================

Batch: A2                Roll No.: 16010423075                Experiment No.: 09
Title: Software Quality Management and Statistical Process Control

________________________________________________________________________________
Aim: To study Software Quality Management and apply Statistical Process Control 
(SPC) techniques to software process/defect data.
________________________________________________________________________________
Resources needed:
Computer system, Python/Excel, software defect or process data, and a 
spreadsheet/programming environment for calculation and visualization of 
control charts.
________________________________________________________________________________


================================================================================
1. THEORY & CONCEPTS
================================================================================

1.1 Software Quality Management (SQM):
Software Quality Management (SQM) is a planned, systematic, and organizational 
discipline designed to guarantee that software development processes, lifecycle 
activities, and final deliverables strictly conform to established requirements, 
statutory benchmarks, and customer expectations.

SQM encompasses three primary pillars (derived from Juran's Quality Trilogy and ISO 9001):
1. Quality Planning (QP): Defining quality goals, process standards, verification 
   criteria, and metrics frameworks.
2. Quality Assurance (QA): Process-oriented oversight, audits, compliance checks, 
   and continuous refinement to ensure defect prevention.
3. Quality Control (QC): Product-oriented verification, inspection, and dynamic 
   testing to identify and eliminate defects prior to customer delivery.

Major SQM Activities:
--------------------------------------------------------------------------------
1. Quality Planning:
   - Establishing measurable quality objectives (e.g., maximum permissible defect 
     density, response latency benchmarks, code coverage thresholds).
   - Formulating Quality Management Plans (QMP) in alignment with ISO/IEC 25010 
     and IEEE 829 standards.
   - Allocating quality responsibilities across engineering roles.

2. Quality Assurance:
   - Auditing software engineering workflows against organizational standard operating procedures.
   - Instituting peer code review frameworks, linting, and automated CI/CD gating.
   - Facilitating retrospective sessions and Deming’s Plan-Do-Check-Act (PDCA) improvement loops.

3. Quality Control:
   - Executing multi-tiered testing: Unit, Integration, Regression, Mutation, and System testing.
   - Performing static application security testing (SAST) and dynamic penetration testing.
   - Analyzing deliverables against acceptance criteria before sign-off.

4. Measurement & Quantitative Metric Collection:
   - Tracking quantitative engineering indicators: defect count per module, defect density 
     (defects / KLOC), defect removal efficiency (DRE), cyclomatic complexity, and test coverage.

5. Process Analysis:
   - Investigating performance trends, variance patterns, and systemic bottlenecks.
   - Applying Root Cause Analysis (RCA) techniques such as Ishikawa (Fishbone) diagrams 
     and the 5-Whys methodology.

6. Continuous Improvement:
   - Implementing corrective and preventive actions (CAPA) based on empirical metrics.
   - Calibrating development practices to reduce defect injection rates in future iterations.


1.2 Statistical Process Control (SPC) in Software Engineering:
Statistical Process Control (SPC) is an industry-standard quantitative methodology 
pioneered by Walter A. Shewhart (1924) and popularized by W. Edwards Deming. SPC employs 
rigorous statistical principles to continuously monitor, evaluate, and stabilize a process 
over time by differentiating between normal (common-cause) and abnormal (special-cause) variation.

In traditional manufacturing, SPC monitors physical dimensions. In Software Engineering, 
SPC is applied to intellectual and technical workflows to monitor:
- Defect counts detected across successive modules or testing stages.
- Defect density (defects per Thousand Lines of Code - KLOC).
- Code review defect detection rates.
- Build failure frequencies and integration regression counts.
- Lead time, sprint cycle time, and mean time to remediate (MTTR).

Significance of Process Stability in Software:
- A "stable" software process does NOT imply zero defects. Rather, it means the process 
  is mathematically predictable and operating within its natural statistical variance band.
- When a software process is in statistical control, management can reliably forecast 
  effort, quality, and delivery schedules.
- If special-cause variation emerges, engineering teams can pinpoint and eradicate the root 
  cause rather than making haphazard process changes that destabilize the entire workflow.


1.3 Types of Variation in SPC:
1. Common-Cause (Random / Systemic) Variation:
   - Inherent to the process design and present under normal operating conditions.
   - Arises from routine factors such as slight variations in developer productivity, 
     routine task complexity differences, or ambient tooling performance.
   - The process is considered mathematically stable and predictable.
   - Remediation requires management-level system/process redesign (e.g., upgrading toolchains).

2. Special-Cause (Assignable) Variation:
   - Arises from external, sporadic, or unpredicted disruptions not intrinsic to the process.
   - Examples in software: An inexperienced developer working without peer review, a sudden 
     unannounced API change by a third-party vendor, a severely corrupt test environment, 
     or abrupt requirements churn during a sprint freeze.
   - Evidenced by data points breaching control limits or exhibiting non-random patterns.
   - Demands immediate localized root-cause investigation and corrective intervention.


1.4 Control Charts & Structure:
A Control Chart is a two-dimensional time-series plot containing:
1. Central Line (CL): The mathematical average / mean (c̄ or x̄) of the quality measure.
2. Upper Control Limit (UCL): Typically set at CL + 3σ (upper 3-sigma natural process limit).
3. Lower Control Limit (LCL): Typically set at CL - 3σ (lower 3-sigma limit, bounded at 0 
   when measuring non-negative defect counts).
4. Warning Limits (UWL & LWL): Placed at ±2σ, alerting teams to incipient shifts.

In accordance with the 3-sigma rule (Chebyshev's inequality & normal distribution approximation):
- ~68.27% of observations fall within ±1σ (Zone C).
- ~95.45% of observations fall within ±2σ (Zone B).
- ~99.73% of observations fall within ±3σ (Zone A).
- Any point outside ±3σ has a probability of only ~0.27% under random chance, providing an 
  overwhelmingly confident statistical signal of special-cause variation.


1.5 Attribute Control Charts: The c-Chart:
When monitoring software defect counts:
- Inspection units are equal or standardized (e.g., modules, inspection sessions of similar scope).
- Defects are discrete counts occurring across an area of opportunity.
- The underlying occurrence of defects follows a Poisson distribution.

Under the Poisson distribution:
- Mean (μ) = c̄
- Variance (σ²) = c̄
- Standard Deviation (σ) = √c̄

Mathematical Formulation for the c-Chart:
- Sample Size: n inspection units / modules
- Defect counts per module: c₁, c₂, c₃, ..., cₙ
- Total defects: Σcᵢ
- Central Line (CL):
      c̄ = (Σcᵢ) / n
- Standard Deviation:
      σ = √c̄
- Upper Control Limit:
      UCL = c̄ + 3√c̄
- Lower Control Limit:
      LCL = c̄ - 3√c̄    (If LCL < 0, set LCL = 0, as negative counts are impossible)
- Upper Warning Limit (2σ):
      UWL = c̄ + 2√c̄
- Lower Warning Limit (2σ):
      LWL = max(0, c̄ - 2√c̄)


================================================================================
2. PROCEDURE
================================================================================

1. Characteristic Selection: Select the quantitative software quality metric to monitor 
   (e.g., number of defects identified per software module during formal test execution).
2. Sequential Data Collection: Record observations chronologically in the order that modules 
   complete unit, integration, or system testing.
3. Data Ingestion: Input observed counts into a computational script (Python / NumPy / Matplotlib) 
   or spreadsheet.
4. Parameter Computation:
   - Compute the total defect count Σcᵢ and the number of modules n.
   - Calculate the central line c̄ = Σcᵢ / n.
   - Compute standard deviation σ = √c̄.
   - Calculate UCL = c̄ + 3√c̄ and LCL = max(0, c̄ - 3√c̄).
   - Calculate 2-sigma warning limits (UWL and LWL).
5. Chart Visualization: Construct the time-series plot with sequential module index on the X-axis 
   and defect counts on the Y-axis. Render CL, UCL, LCL, warning zones, and data markers.
6. Process Examination (Statistical Rules Check):
   - Check if any data point exceeds UCL or falls below LCL (Rule 1).
   - Check for Western Electric / Nelson patterns (e.g., runs of 8 or more consecutive points 
     on one side of CL, 6 continuously ascending/descending points).
7. Root Cause Analysis & Interpretation: Formulate an engineering interpretation regarding 
   process stability, document findings, and specify corrective actions if needed.
8. Artifact Generation: Produce the final control chart graphic and calculation sheet for lab submission.


================================================================================
3. CALCULATIONS & EXPERIMENTAL DATA
================================================================================

Dataset: Defect counts observed across 10 software modules
Observations (cᵢ): 4, 6, 5, 7, 3, 4, 6, 5, 8, 2
Number of observations (n): 10

Step-by-Step Manual Arithmetic Calculations:
--------------------------------------------------------------------------------
1. Sum of defect counts (Σcᵢ):
   Σcᵢ = 4 + 6 + 5 + 7 + 3 + 4 + 6 + 5 + 8 + 2 = 50 defects

2. Average defect count (Central Line, c̄):
   c̄ = (Σcᵢ) / n = 50 / 10 = 5.0 defects/module

3. Standard Deviation (σ):
   σ = √c̄ = √5 ≈ 2.236067977 ≈ 2.2361

4. 3-Sigma Control Limits:
   - Upper Control Limit (UCL):
     UCL = c̄ + 3√c̄
     UCL = 5.0 + 3 × 2.236068 = 5.0 + 6.708204 = 11.7082 ≈ 11.71

   - Lower Control Limit (LCL):
     LCL_raw = c̄ - 3√c̄
     LCL_raw = 5.0 - 3 × 2.236068 = 5.0 - 6.708204 = -1.7082
     Because defect counts cannot be negative:
     LCL = max(0, -1.7082) = 0.0

5. 2-Sigma Warning Limits:
   - Upper Warning Limit (UWL):
     UWL = c̄ + 2√c̄ = 5.0 + 2 × 2.236068 = 5.0 + 4.472136 = 9.4721 ≈ 9.47

   - Lower Warning Limit (LWL):
     LWL = max(0, c̄ - 2√c̄) = max(0, 5.0 - 4.472136) = 0.5279 ≈ 0.53

6. 1-Sigma Band:
   - Upper 1σ = 5.0 + 2.2361 = 7.2361 ≈ 7.24
   - Lower 1σ = 5.0 - 2.2361 = 2.7639 ≈ 2.76


Tabular Observation Log & Process Zone Analysis:
--------------------------------------------------------------------------------
| Module ID  | Defects (cᵢ) | Deviation (cᵢ - c̄) | Zone Location    | Control Status |
|:-----------|:------------:|:-------------------:|:-----------------:|:--------------:|
| Module 1   |      4       |        -1.00        | Zone C (within 1σ)| In Control     |
| Module 2   |      6       |        +1.00        | Zone C (within 1σ)| In Control     |
| Module 3   |      5       |        +0.00        | On Central Line   | In Control     |
| Module 4   |      7       |        +2.00        | Zone C (within 1σ)| In Control     |
| Module 5   |      3       |        -2.00        | Zone C (within 1σ)| In Control     |
| Module 6   |      4       |        -1.00        | Zone C (within 1σ)| In Control     |
| Module 7   |      6       |        +1.00        | Zone C (within 1σ)| In Control     |
| Module 8   |      5       |        +0.00        | On Central Line   | In Control     |
| Module 9   |      8       |        +3.00        | Zone B (1σ to 2σ) | In Control     |
| Module 10  |      2       |        -3.00        | Zone B (1σ to 2σ) | In Control     |
--------------------------------------------------------------------------------


================================================================================
4. PYTHON IMPLEMENTATION CODE & TERMINAL OUTPUT
================================================================================

Script Name: `spc_quality_control.py`
Path: [spc_quality_control.py](file:///Users/priyanshu/Desktop/Projects/usecases/spc_quality_control.py)

```python
"""
Software Quality Management & Statistical Process Control (SPC)
Experiment No. 09 - STQA
Somaiya Vidyavihar University
"""
import math
import matplotlib.pyplot as plt
import numpy as np

def compute_c_chart(defects, labels=None):
    n = len(defects)
    if labels is None:
        labels = [f"Module_{i+1}" for i in range(n)]

    total_defects = sum(defects)
    c_bar = total_defects / n
    sigma = math.sqrt(c_bar)

    ucl = c_bar + 3 * sigma
    lcl_raw = c_bar - 3 * sigma
    lcl = max(0.0, lcl_raw)

    uwl = c_bar + 2 * sigma
    lwl = max(0.0, c_bar - 2 * sigma)

    upper_1s = c_bar + 1 * sigma
    lower_1s = max(0.0, c_bar - 1 * sigma)

    violations = []
    for i, c in enumerate(defects):
        if c > ucl:
            violations.append((i, labels[i], c, f"Above UCL ({ucl:.2f}) - Special Cause"))
        elif c < lcl_raw and lcl_raw > 0:
            violations.append((i, labels[i], c, f"Below LCL ({lcl:.2f}) - Special Cause"))

    return {
        "n": n, "labels": labels, "defects": defects,
        "total_defects": total_defects, "c_bar": c_bar,
        "sigma": sigma, "ucl": ucl, "lcl": lcl,
        "uwl": uwl, "lwl": lwl, "violations": violations
    }

# Execute for manual dataset: [4, 6, 5, 7, 3, 4, 6, 5, 8, 2]
```

Execution Command:
```bash
python3 spc_quality_control.py
```

Execution Output:
```text
==============================================================================
 EXPERIMENT 09: ILLUSTRATIVE LAB DATASET (10 MODULES) 
==============================================================================
Number of observations (n) : 10
Total defect count (Σcᵢ)   : 50
Average defects (c̄)        : 5.0000
Standard deviation (√c̄)    : 2.2361
------------------------------------------------------------------------------
CONTROL LIMITS:
  Central Line (CL)          : 5.0000
  Upper Control Limit (UCL)  : 11.7082  (c̄ + 3√c̄)
  Lower Control Limit (LCL)  : 0.0000  (c̄ - 3√c̄, truncated to 0)
  Upper Warning Limit (UWL)  : 9.4721  (c̄ + 2√c̄)
  Lower Warning Limit (LWL)  : 0.5279  (c̄ - 2√c̄)
------------------------------------------------------------------------------
OBSERVATION LOG & PROCESS STATUS:
Module/Period   | Defects (cᵢ) | Deviation (cᵢ - c̄) | Zone / Status
------------------------------------------------------------------------------
Module_1        | 4            |              -1.00 | Zone C (In Control, ±1σ)
Module_2        | 6            |              +1.00 | Zone C (In Control, ±1σ)
Module_3        | 5            |              +0.00 | Zone C (In Control, ±1σ)
Module_4        | 7            |              +2.00 | Zone C (In Control, ±1σ)
Module_5        | 3            |              -2.00 | Zone C (In Control, ±1σ)
Module_6        | 4            |              -1.00 | Zone C (In Control, ±1σ)
Module_7        | 6            |              +1.00 | Zone C (In Control, ±1σ)
Module_8        | 5            |              +0.00 | Zone C (In Control, ±1σ)
Module_9        | 8            |              +3.00 | Zone B (±1σ to ±2σ)
Module_10       | 2            |              -3.00 | Zone B (±1σ to ±2σ)
------------------------------------------------------------------------------
PROCESS VERDICT: IN STATISTICAL CONTROL.
All defect counts fall within [LCL, UCL]. Variation is purely common-cause.
==============================================================================
[✓] Saved high-resolution control chart to: spc_control_chart.png
```


================================================================================
5. RESULTS & CONTROL CHART VISUALIZATION
================================================================================

Generated Control Chart Image:
The high-resolution visualization is saved in the repository at:
[spc_control_chart.png](file:///Users/priyanshu/Desktop/Projects/usecases/spc_control_chart.png)

Statistical Process Analysis Findings:
1. Limit Containment:
   All ten module observations fall strictly within the computed control limits [LCL = 0.00, UCL = 11.71]. 
   The maximum observed defect count is 8 (Module 9) and the minimum is 2 (Module 10). Both remain well 
   inside the 3-sigma thresholds.
2. Absence of Warning Limit Breaches:
   No module breached the Upper Warning Limit (UWL = 9.47) or Lower Warning Limit (LWL = 0.53).
3. Run and Trend Evaluation:
   - Data points oscillate evenly above and below the Central Line (CL = 5.0).
   - There are no runs of 8 or more consecutive points on either side of the center line.
   - There are no continuous upward or downward trends of 6 consecutive points.
4. Process Health Conclusion:
   The software testing process exhibits **statistical process stability**. Observed variations 
   are attributable entirely to common causes (routine variability inherent in module complexity 
   and standard developer inspection). No special-cause intervention is currently mandated.


================================================================================
6. ANSWERS TO EXPERIMENT QUESTIONS
================================================================================

--------------------------------------------------------------------------------
Question 1: What is Software Quality Management? Explain its major activities.
--------------------------------------------------------------------------------
Answer:
Software Quality Management (SQM) is an umbrella management and engineering framework 
comprising planned, systematic actions required to ensure that software development processes 
and work products satisfy specified user, technical, and organizational quality requirements. 
Rather than relying purely on end-of-lifecycle testing, SQM emphasizes defect prevention, 
continuous measurement, and process maturity.

Its major activities include:
1. Quality Planning (QP):
   - Formulating quality objectives, acceptance standards, and risk criteria.
   - Establishing documentation frameworks, testing schedules, and tooling pipelines.
2. Quality Assurance (QA):
   - Designing and auditing developmental processes, coding standards, and compliance gates.
   - Providing organizational confidence that quality benchmarks are systematically met.
3. Quality Control (QC):
   - Executing operational verification activities (static analysis, unit/integration testing, 
     mutation testing, security scanning, performance benchmarking).
   - Identifying, logging, and verifying fixes for software defects in work products.
4. Software Measurement & Metrics:
   - Empirically quantifying process performance (e.g., defect density, defect removal efficiency, 
     code coverage, MTBF, sprint cycle time).
5. Process Analysis:
   - Evaluating metric trends and determining whether process deviations stem from common 
     or assignable causes.
6. Continuous Improvement:
   - Instituting Kaizen principles and corrective/preventive actions (CAPA) via Deming's 
     Plan-Do-Check-Act (PDCA) cycle to permanently eliminate recurring defects.


--------------------------------------------------------------------------------
Question 2: What is Statistical Process Control (SPC)? Why is SPC useful in software engineering?
--------------------------------------------------------------------------------
Answer:
Statistical Process Control (SPC) is a quantitative, data-driven technique that employs 
statistical charts and control limits to monitor a process over time, distinguishing normal 
(common-cause) variation from abnormal (special-cause) variation.

Usefulness in Software Engineering:
1. Objectivity Over Intuition: Replaces subjective developer opinions with empirical statistical 
   boundaries (CL, UCL, LCL) to evaluate build and testing health.
2. Early Warning System: Alerts project managers to assignable disturbances (e.g., sudden defect spikes 
   caused by inexperienced hires or third-party SDK failures) before release deadlines.
3. Distinguishes When to Intervene vs. When to Refrain: Prevents "tampering" (overreacting to routine, 
   common-cause fluctuations) while mandating swift root-cause analysis when special causes arise.
4. Predictability & Forecasting: A stable process yields predictable defect rates, enabling accurate 
   estimation of testing effort, resource allocation, and project release dates.
5. Verification of Process Changes: When a new software engineering practice is introduced (e.g., 
   pair programming or automated mutation testing), SPC clearly verifies whether the central defect 
   rate has experienced a statistically significant reduction.


--------------------------------------------------------------------------------
Question 3: Explain common-cause and special-cause variation with suitable examples.
--------------------------------------------------------------------------------
Answer:

1. Common-Cause Variation (Chance / Random Causes):
   - Nature: Random, expected variation inherent in the design and architecture of the process itself. 
     It is consistently present across all operating periods.
   - Statistical Behavior: Points scatter randomly within the Upper and Lower Control Limits. The process 
     is stable and mathematically predictable.
   - Action Required: Requires structural redesign or leadership-driven systemic changes; local firefighting 
     does not fix common causes.
   - Software Examples:
     * Natural variations in developer typing speed, day-to-day productivity, or cognitive fatigue.
     * Minor differences in the inherent algorithmic complexity across standard CRUD modules.
     * Routine slight discrepancies in execution latency due to background OS scheduler tasks.

2. Special-Cause Variation (Assignable Causes):
   - Nature: Unpredicted, intermittent, and external disturbances not part of the normal process.
   - Statistical Behavior: Points fall outside UCL/LCL or manifest non-random patterns (runs, trends, hugging).
   - Action Required: Immediate localized intervention—conduct root-cause analysis (Ishikawa/5-Whys) 
     and eliminate the specific trigger.
   - Software Examples:
     * A sudden spike of 25 defects in Module 7 because an unverified third-party library with breaking API changes was merged.
     * A sharp drop in review efficiency because a key senior architect was pulled into an emergency escalation.
     * Severe database connection timeouts during a sprint because network infrastructure misconfigurations 
       throttled test staging containers.


--------------------------------------------------------------------------------
Question 4: What are CL, UCL, and LCL in a control chart?
--------------------------------------------------------------------------------
Answer:
1. Central Line (CL):
   - Represents the mathematical average (mean) value of the monitored process characteristic across 
     all historical observations:
         CL = c̄ = (Σcᵢ) / n
   - It acts as the reference baseline representing expected performance under equilibrium.

2. Upper Control Limit (UCL):
   - Represents the highest statistically acceptable threshold for process variation under common causes.
   - Positioned 3 standard deviations above the central line:
         UCL = c̄ + 3σ = c̄ + 3√c̄
   - Any observation exceeding UCL signals special-cause defect generation requiring immediate investigation.

3. Lower Control Limit (LCL):
   - Represents the lowest statistically expected boundary under common causes.
   - Positioned 3 standard deviations below the central line:
         LCL = c̄ - 3σ = c̄ - 3√c̄
   - If the mathematical result is negative, LCL is truncated to 0 (since defect counts cannot be negative).
   - Note: In defect monitoring, an observation dropping below a positive LCL may indicate either 
     genuine breakthrough process improvement or superficial testing where testers failed to report bugs.


--------------------------------------------------------------------------------
Question 5: Explain the construction and interpretation of a c-chart for software defect counts.
--------------------------------------------------------------------------------
Answer:
Construction:
1. Sampling Unit: Ensure inspection units are of equivalent scope/size (e.g., software modules of comparable size).
2. Data Aggregation: Tally the count of defects cᵢ detected in each module i = 1, 2, ..., n.
3. Compute Central Line: Calculate c̄ = (Σcᵢ) / n.
4. Compute Control Limits:
   - UCL = c̄ + 3√c̄
   - LCL = max(0, c̄ - 3√c̄)
5. Compute Warning Limits (Optional but recommended):
   - UWL = c̄ + 2√c̄, LWL = max(0, c̄ - 2√c̄)
6. Graphing: Plot module sequence numbers on the horizontal X-axis and defect counts on the vertical Y-axis. 
   Draw horizontal lines for CL (solid), UCL (dashed red), and LCL (dashed red). Connect sequential defect 
   points with straight line segments.

Interpretation:
- In-Control State: If all points fall within [LCL, UCL] and demonstrate random oscillation around CL without 
  clusters, trends, or zone breaches, the process is in statistical control. Variation is purely common-cause.
- Out-of-Control State: If any point breaches UCL (or LCL > 0), or if non-random pattern rules are triggered 
  (e.g., 8 consecutive points on one side of CL, 6 points continuously ascending), the process is unstable. 
  Testing or coding processes must be paused for root cause identification.


--------------------------------------------------------------------------------
Question 6: Differentiate between Quality Assurance (QA) and Quality Control (QC).
--------------------------------------------------------------------------------
Answer:

| Dimension             | Quality Assurance (QA)                             | Quality Control (QC)                             |
|:----------------------|:---------------------------------------------------|:-------------------------------------------------|
| **Focus**             | Process-oriented (How the software is built)       | Product-oriented (What is built)                 |
| **Primary Goal**      | Defect Prevention                                  | Defect Detection & Correction                    |
| **Approach**          | Proactive (Establishes standards before errors)    | Reactive (Finds bugs after artifacts exist)      |
| **Lifecycle Stage**   | Spans entire SDLC continuously                     | Performed during and following build execution   |
| **Core Activities**   | Process audits, peer reviews, tool standards, CAPA | Unit/System testing, SAST/DAST scans, test execution |
| **Responsibility**    | Entire team & organizational management            | Specialized testing/QA verification engineers    |
| **Techniques**        | CMMI, ISO 9001, PDCA cycle, training, guidelines   | Functional tests, JMeter load tests, ZAP scans   |
| **Deliverable**       | Quality plans, audit logs, standard procedures     | Test execution reports, defect logs, bug metrics |


--------------------------------------------------------------------------------
Question 7: For defect counts 4, 6, 5, 7, 3, 4, 6, 5, 8, 2, calculate c̄, UCL, and LCL for a c-chart and interpret the result.
--------------------------------------------------------------------------------
Answer:
Given:
- Sample observations: c = [4, 6, 5, 7, 3, 4, 6, 5, 8, 2]
- Number of observations (n) = 10

Calculations:
1. Total defect count:
   Σcᵢ = 4 + 6 + 5 + 7 + 3 + 4 + 6 + 5 + 8 + 2 = 50

2. Average defect count (Central Line, c̄):
   c̄ = (Σcᵢ) / n = 50 / 10 = 5.0

3. Standard Deviation (σ):
   σ = √c̄ = √5 ≈ 2.2361

4. Upper Control Limit (UCL):
   UCL = c̄ + 3√c̄ = 5.0 + 3(2.2361) = 5.0 + 6.7082 = 11.7082 ≈ 11.71

5. Lower Control Limit (LCL):
   LCL = c̄ - 3√c̄ = 5.0 - 3(2.2361) = 5.0 - 6.7082 = -1.7082
   Because defect counts cannot be negative:
   LCL = 0.0

Interpretation:
- The calculated control limits are CL = 5.00, UCL = 11.71, and LCL = 0.00.
- Examining all ten module defect counts:
  * Lowest defect count = 2 (Module 10) ≥ LCL (0.00)
  * Highest defect count = 8 (Module 9) ≤ UCL (11.71)
- Every single observation lies strictly within the 3-sigma control limits [0, 11.71].
- Furthermore, observations fluctuate symmetrically around the mean (5.00) with no runs of 8 or more 
  consecutive points on one side of the center line, and no steady upward or downward trends across 6 points.
- **Conclusion**: The software inspection process is **in statistical control**. The observed fluctuations 
  represent normal common-cause variation, and the process is predictable. No special-cause intervention 
  is warranted.


================================================================================
7. OUTCOMES
================================================================================
Upon completing this experiment:
1. Understood the foundational concepts, lifecycle activities, and organizational pillars 
   of Software Quality Management (Quality Planning, Assurance, Control, and Continuous Improvement).
2. Explained the purpose of Statistical Process Control (SPC) in monitoring software engineering 
   processes and distinguishing common-cause from special-cause variation.
3. Learned how to select appropriate SPC control charts (attributes vs. variables) based on the nature 
   of the software quality data.
4. Formulated and calculated the central line (CL) and 3-sigma upper/lower control limits (UCL, LCL) 
   for discrete defect-count data using Poisson distribution parameters (c-chart).
5. Interpreted control-chart results, analyzed zone distributions, and successfully evaluated whether 
   a software development process is operating in statistical control.


================================================================================
8. CONCLUSION
================================================================================
The concepts of Software Quality Management and Statistical Process Control were studied and 
empirically demonstrated. Software defect count data across ten modules were analyzed using a 
Shewhart c-chart. The central line (c̄ = 5.00) and control limits (UCL = 11.71, LCL = 0.00) were 
mathematically derived and verified via Python computational modeling. The analysis revealed that 
all observations fall strictly within the natural control limits without non-random patterns, 
confirming that the software testing process is operating in a stable state of statistical control 
governed solely by common-cause variation.


================================================================================
GRADE & EVALUATION
================================================================================

Grade: AA / AB / BB / BC / CC / CD / DD

Signature of Faculty In-Charge: ______________________    Date: ______________


================================================================================
REFERENCES
================================================================================
1. Roger S. Pressman and Bruce R. Maxim, *Software Engineering: A Practitioner's Approach*, 
   Eighth Edition, McGraw-Hill Education, 2015.
2. Stephen H. Kan, *Metrics and Models in Software Quality Engineering*, Second Edition, 
   Addison-Wesley Professional, 2002.
3. M. J. Khosrowpour, *Software Quality Assurance*, Idea Group Publishing.
4. ISO 9001 Quality Management Standards, https://www.iso.org/iso-9001-quality-management.html
5. American Society for Quality (ASQ) - Statistical Process Control (SPC), 
   https://asq.org/quality-resources/statistical-process-control
6. NIST/SEMATECH e-Handbook of Statistical Methods, 
   https://www.itl.nist.gov/div898/handbook/
================================================================================
