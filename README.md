# Deformity identification

#### Description
A command-line program that classifies the type and severity of spinal 
deformities (kyphosis, lordosis, scoliosis) from angle entered by the user.

## Features
- Takes the angle for each deformity as input
- Classify scoliosis as normal / mild / moderate / severe
- Classify lumbarlordosis as normal / hypolordosis / hyperlordosis
- Classify cervicallordosis as normal / hypolordosis / hyperlordosis
- Classify kyphosis as normal / hypokyphosis / hyperkyphosis

## How to run 
    python project.py
example input and output:
input: scoliosis, 10.5
output: SCOLIOSIS at 10.5 degrees is mild
notice: this tool is for screening purposes only and is not a medical diagnosis. please consult a quaalified healthcare professional.

## Files
- project.py: main program. Functions: main(), get_angle(), classify(), is_valid_angle()
- test_project.py: pytest tests, including boundary values
- requirements.txt: pytest

## Design decisions
- input is manually entered angles, not images or CSV, to keep the
  scope manageable
- boundaries between references have a little diffrent, and we choose this boundaries
- scoliosis uses Cobb angle thresholds: below 10 normal,
  10-25 mild, 25-40 moderate, above 40 severe.
- kyphosis uses this angle thresholds: below 20 hypokyphosis,
  20-45 normal, above 45 hyperkyphosis
- lumbarlordosis uses this angle thresholds: below 40 hypolordosis,
  40-60 normal, above 60 hyperlordosis
- cervicallordosis uses this angle thresholds: below 20 hypolordosis,
  20-40 normal, above 40 hyperlordosis

## limitations
Results are approximate and for educational use only. Cobb angle is
measured on X-ray; this program is not a diagnostic tool.

## References
1. "severity and treatment recommendation for AIS based on cobb angle"
   (Table 1), Jornal of EOR, 2024;9(7):676-684,
   doi: 10.1530/EOR-23-0162
2. "Common Radiographic Measurements" (Tables 9.1-9.3): normal cervical,
   thoracic and lumbar curvature), musculoskeletalkey.com/commom-radiographic-measurements
3. Scoliosis Research Society, "Kyphosis" (patient page), srs.org

