# SWYNEX Internship — Task 1: Design Architecture

This repo has my submission for Task 1 of the SWYNEX Cloud Computing Internship (**Demo web deployment — simulated**). Everything here uses the synthetic practice files provided in the task brief. I did not use any real cloud accounts, credentials, or personal data.

## Files in this repo
- `architecture-diagram.png` — My architecture diagram showing the Identity, Network, and Storage boundaries for `local` and `preview`.
- `validate_and_process.py` — A short Python script I used to check the data and calculate total storage cost.
- `practice-data.csv` & `mock-input.json` — The original supplied input files (24 records, 5 fields).
- `data-dictionary.csv` — Field list and meanings from the task.
- `working-output.csv` — Output CSV with `total_storage_cost` (`storage_gb * unit_cost`) added.
- `validation-results.csv` — Results from the three required test cases (`T01`, `T02`, `T03`).

## What the fields mean
- `component` — Resource type (`compute`, `storage`, or `network`)
- `environment` — Sandbox target (`local` or `preview`)
- `requests` — Simulated request count (0 or higher)
- `storage_gb` — Storage size in GB (must be greater than 0)
- `unit_cost` — Simulated cost per GB (must be greater than 0)

## How I structured the architecture
- **Identity:** Separated user access, CI/CD deployment access, and app/storage access using roles instead of hardcoded keys.
- **Network:** Put the API Gateway/WAF in a public edge subnet (`10.0.1.0/24`) and kept the `local` and `preview` compute instances in a private subnet (`10.0.2.0/24`) so they aren't directly exposed.
- **Storage:** Kept object/state storage encrypted (AES-256) behind private endpoints.

## Notes, assumptions, and limitations
- I assumed `unit_cost` represents the cost per GB of storage so I could calculate a simple total cost column in `working-output.csv`.
- Only `local` and `preview` are allowed in this sandbox setup. One thing I noticed in the data is that `preview` uses more total storage (102 GB across 13 records) than `local` (62 GB across 11 records).
- Since this is a simulated dataset, request counts are static snapshots rather than live traffic, and I didn't include multi-region failover or real auto-scaling configs.

## How to run it yourself
1. Make sure Python and `pandas` are installed (`pip install pandas`).
2. Run:
   ```bash
   python validate_and_process.py
   ```
3. Check the generated `working-output.csv` and `validation-results.csv` files.
