# Saudi Electricity Generation Mix

See how Saudi Arabia’s reliance on oil and gas for electricity changed, and compare solar and wind across the GCC.

![Published Saudi electricity dashboard showing generation, fuel mix, and Gulf benchmarks](assets/dashboard.jpg)

**Open-data case study · Power BI and DAX · Saudi Arabia and the GCC, 2000–2024**

[Website case study](https://aalaklabi.com/en/work/saudi-electricity/) · [Interactive dashboard](https://aalaklabi.com/dashboards/saudi-electricity/)

Saudi Arabia generated **454.64 TWh** in 2024, up from **350.64 TWh** in 2015. In the 2024 snapshot, oil accounted for **34.50%**, gas **63.34%**, and solar plus wind **2.16%** of generation.

## Model and measurements

| Measure | Definition |
| --- | --- |
| Total generation | Published national electricity generation in TWh |
| Fuel generation | Published TWh for a fuel, country and year |
| Fuel share | Fuel generation ÷ national total generation |
| Solar and wind share | Combined solar and wind TWh ÷ national total generation |

The input grain is country and year. The reporting model reshapes fuel columns into a long country × year × fuel fact with calendar, country and fuel dimensions. The published national total is the denominator. Blank source values remain missing. Generation describes domestic production in TWh.

~~~dax
Generation TWh = SUM(Generation[GenerationTWh])
Generation Share = DIVIDE([Generation TWh], [Published Country Total TWh])
~~~

## Reproduce

Download the [verified OWID snapshot](https://raw.githubusercontent.com/owid/energy-data/e7897aed55b514b8d16e0a3d8f1518789ac3de31/owid-energy-data.csv). Then run:

~~~sh
python reproduce.py /path/to/owid-energy-data.csv
~~~

The program checks country/year uniqueness and reproduces the selected Saudi and GCC indicators. The Vision 2030 renewable benchmark shown in the dashboard is a policy goal that uses a broader category than solar plus wind.

[Dictionary and licensing](DATA.md) · [OWID energy methodology](https://ourworldindata.org/energy)
