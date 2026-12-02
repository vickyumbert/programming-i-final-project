# programming-i-final-project

## Group members
- Maria Victòria Umbert Bosch (@vickyumbert)
- Mar Ciaurriz Lalueza (@MarCiaurriz)
- David Rifé (@DavidRifeM)
- Àlex Faura Hospedales (@AlexFaura10)

## Part 2: Data-Driven Analysis
We compare the concentration of entire-home/apt listings among Barcelona hosts
between two Inside Airbnb releases.

### Datasets
- Barcelona, 17 September 2026 — [Download detailed listings](https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz)
- Barcelona, 14 December 2025 — [Download detailed listings](https://data.insideairbnb.com/spain/catalonia/barcelona/2025-12-14/data/listings.csv.gz)

### Variables and subset
We use `host_id` to count listings per host and `room_type` to select `Entire home/apt` listings.
For each release, we calculate the share of selected listings owned by the top 10% of hosts.

### Finding
In December 2025, the top 10% of hosts by listing count controlled 63.83% of
the selected listings. In September 2026, they controlled 62.26%, a decrease of
1.57 percentage points.

The comparison is shown in `reports/graph3.png`.

## How to run Part 1

Create and activate the Conda environment, install the project, and run the simulation:

```bash
conda env create -f environment.yml
conda activate trial_pot
pip install -e .
python main.py
```
The simulation generates `graph1.png` and `graph2_v0.png` in the `reports/` folder.


## How to run Part 2

Download both datasets using the links above and save them in the `data/` folder with these filenames:

- `bcn_2025-12.csv.gz` — Barcelona, 14 December 2025
- `bcn_2026-09.csv.gz` — Barcelona, 17 September 2026

Open `notebooks/part2.ipynb` in VS Code, select the `trial_pot` Python kernel, and run all cells from top to bottom. The notebook saves `reports/graph3.png`.
