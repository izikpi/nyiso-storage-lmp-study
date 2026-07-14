# Utility-Scale Energy Storage and LMP Formation in NYISO

Analytical study of how utility-scale energy storage reshapes Locational
Marginal Price (LMP) formation in the New York Independent System Operator
(NYISO) market, completed as a solo research assignment for Power
Generation, Operation and Control at Rensselaer Polytechnic Institute,
Fall 2025.

## Overview

New York's Climate Leadership and Community Protection Act (CLCPA) mandates
3,000 MW of energy storage by 2030 in support of a 70%-renewable grid. At
that scale, Energy Storage Resources (ESRs) stop being price-takers and
start being **price-makers** — their collective charge/discharge decisions
move the system's net load enough to change the marginal unit. This study
derives what that means for LMP formation and applies it to NYISO's
specific market design.

### The core result

The defining feature of storage in the unit-commitment problem is the
State of Charge (SOC) constraint, which couples every dispatch interval to
every future interval. Taking the Lagrangian of the security-constrained
unit commitment (SCUC) and applying first-order optimality conditions, the
nodal price decomposes as:

```
LMP(i,t) = λ_sys(t) + μ_cong(i,t) + μ_loss(i,t) + γ(t)
```

where **γ(t) — the shadow price of the SOC constraint — is the
intertemporal opportunity cost of stored energy**: the value of
discharging now versus holding for a future interval. Expected future
price spikes raise γ(t) today, meaning the current LMP depends on future
system states. The formulation follows Mohsenian-Rad's price-maker model
for large storage in nodal markets, with charge/discharge exclusivity
enforced through binary variables in a mixed-integer linear program.

### Application to NYISO

- **Participation models** — NYISO's *ISO-Managed* model (operator submits
  physical limits and efficiency; SCUC co-optimizes the schedule and
  guarantees SOC feasibility) versus the *Self-Managed* model (operator
  manages SOC internally and embeds its own opportunity-cost estimate
  γ(t) into strategic energy bids — true price-maker behavior at the cost
  of feasibility risk).
- **Dual participation** — capacity allocated to Regulation Service leaves
  the energy stack, so the regulation opportunity cost becomes a floor on
  the energy bid, influencing LMPs even without energy dispatch.
- **Price-volatility smoothing** — storage charges into the midday solar
  "belly" (a price floor) and discharges into the evening "neck" (a price
  ceiling), damping the duck-curve price swing (Figure 1).
- **Congestion relief in downstate load pockets** — Zones J (NYC) and K
  (Long Island) carry disproportionate demand against local low-cost
  generation (Figure 2). Locally sited storage charging from off-peak
  upstate wind and discharging at peak displaces oil-fired peakers,
  lowering the congestion component μ_cong and zonal price separation.
- **Revenue cannibalization** — as penetration approaches 3 GW, arbitrage
  itself compresses the very spreads it exploits (off-peak prices rise,
  on-peak prices fall), pushing later entrants from pure arbitrage toward
  capacity and ancillary-service value.
- **Forecasting** — Self-Managed bidding leans on day-ahead price
  forecasting (Alam's quadratic-programming spike-prediction approach) to
  time the load-to-generator transition in constrained windows.

## Repository contents

```
nyiso-storage-lmp-study/
├── README.md
├── .gitignore
├── report/
│   └── nyiso_storage_lmp_report.pdf   # full report
└── figures/
    ├── duck_curve.py                  # generates Figure 1
    ├── duck_curve.png
    ├── zonal_demand.py                # generates Figure 2
    └── zonal_demand.png
```

The figure scripts are self-contained (Python 3, numpy + matplotlib):

- `duck_curve.py` — models the NYISO duck curve: a representative summer
  load shape minus Gaussian solar profiles at increasing penetration
  (2020 / 2025 / 2030-CLCPA), annotating the midday belly and the evening
  ramp. The curves are illustrative models, not measured data.
- `zonal_demand.py` — zonal annual energy demand (GWh) across NYISO zones
  A–K, highlighting the J/K downstate load pockets. Values are kept in a
  single dict at the top of the script for easy updating; they are
  consistent with NYISO load data (see the NYISO Load & Capacity Data
  "Gold Book").

```bash
cd figures
python duck_curve.py
python zonal_demand.py
```

## References

Key sources (full citations in the report):

1. H. Mohsenian-Rad, "Coordinated Price-Maker Operation of Large Energy
   Storage Units in Nodal Energy Markets," *IEEE Trans. Power Systems*,
   vol. 31, no. 1, 2016.
2. NYSERDA, "New York State Energy Storage Study," Report 20-34, 2020.
3. NYISO, "ESR Participation Model: Energy Market Design," Market Issues
   Working Group, Sept. 2018.
4. M. Alam, "Day-Ahead Electricity Price Forecasting and Scheduling of
   Energy Storage in LMP Market," *IEEE Access*, vol. 7, 2019.
5. M. Robertson, O. Mirzapour, and K. Palmer, "Charging Up: The State of
   Utility-Scale Electricity Storage in the United States," Resources for
   the Future, Report 25-09, 2025.

Course text: A. J. Wood, B. F. Wollenberg, and G. B. Sheblé, *Power
Generation, Operation, and Control*, 3rd ed., Wiley, 2014. Referenced
works are cited, not redistributed.

## Author

Israel Robert Zikpi — solo research assignment, Power Generation,
Operation and Control, Rensselaer Polytechnic Institute, Fall 2025.
