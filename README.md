# Detlef Diesing

![A silver adatom random walk on Ag(111), an impedance equation and its Nyquist plot](assets/physical-chemistry.png)

## Physical Chemistry, Electrochemistry, Surface Science and Scientific Computing

I am a physical chemist at the University of Duisburg-Essen. I study surfaces and electrochemical interfaces. My work connects experimental measurements with physical models through numerical analysis, curve fitting and simulation.

[Personal homepage](https://detlef-diesing.pro/) · [ORCID](https://orcid.org/0000-0002-5587-2557) · [Google Scholar](https://scholar.google.de/citations?user=jl7qTooAAAAJ)

## Scientific Computing in Physical Chemistry

[Scientific Computing in Physical Chemistry (SCPC)](https://scpc.pro/) brings computation into the physical chemistry laboratory. My teaching aims to help students derive a model, implement it numerically and assess how well it explains experimental data. For example, students can explore how the resistance and capacitance of an electrochemical interface determine the shape and frequency dependence of its impedance spectrum.

## Research interests

- Surface and interface chemistry, including Monte Carlo simulations of adatom diffusion and nanostructure growth
- Electrochemistry, particularly impedance spectroscopy and the quantitative interpretation of electrode processes
- Ultrafast dynamics and charge-carrier processes
- Analytical model development, numerical fitting and reproducible workflows for processing and visualising experimental data

## Selected scientific software and datasets

- [single-atom-diffusion-web-app](https://github.com/ddiesing/single-atom-diffusion-web-app) implements a Monte Carlo simulation of a silver adatom on Ag(111), based on the teaching experiment described by Meyburg and Diesing (2017).
- [bode_fit](https://github.com/ddiesing/bode_fit) provides analytical fitting functions for electrochemical impedance data in Bode plots.
- [water](https://github.com/ddiesing/water) contains measurements of aqueous solutions, including conductivity and its temperature dependence.
- [electrochemistry](https://github.com/ddiesing/electrochemistry) brings together electrochemical datasets and analyses.
- [universal_indicator_conductivity](https://github.com/ddiesing/universal_indicator_conductivity) contains conductivity and indicator measurements.
- [gold](https://github.com/ddiesing/gold) contains experimental data for surface and materials studies.

## Interactive scientific applications

- [Random Walk](https://detlef.diesing.pro/random-walk/) — Follow a silver adatom across Ag(111) or repeat a [trajectory with a fixed seed](https://detlef.diesing.pro/random-walk/?seed=1847528449).
- [Arrhenius](https://detlef-diesing.pro/arrhenius/) — Explore how temperature and activation energy affect a rate constant.
- [Electrochemical Impedance Explorer](https://scpc.pro/apps/impedance-explorer/) — Investigate the frequency response of electrochemical equivalent circuits.

## Selected scientific publications

- D. M. F. Tahboub, U. Telgheder, A. Rostek and D. Diesing (2024). [Electrochemical oxidation of ATMP (Amino Trimethylene Phosphonic Acid) in low-concentrated acidic electrolyte on graphite and glassy carbon electrodes using cyclic voltammetry](https://doi.org/10.1016/j.jelechem.2024.118412). *Journal of Electroanalytical Chemistry* **967**, 118412.
- J. P. Meyburg and D. Diesing (2017). [Teaching the Growth, Ripening, and Agglomeration of Nanostructures in Computer Experiments](https://doi.org/10.1021/acs.jchemed.6b01008). *Journal of Chemical Education* **94**, 1225–1231.

## International scientific cooperation

I welcome collaboration with experimentalists and educators on the analysis of electrochemical measurements, simulations of surface processes and the development of computational laboratory exercises. A shared dataset offers a starting point for comparing models and analysis methods across laboratories.

## Scientific knowledge preservation

My aim is to preserve experimental data together with the measurement conditions, model assumptions and software needed to interpret them. Keeping these materials together helps future researchers and students reproduce an analysis and revisit its conclusions.

<details>
<summary>Reproducing the scientific banner</summary>

With uv installed, run the following commands from the repository root to regenerate the PNG and SVG and check the profile links.

```sh
uv run --locked python scripts/generate_banner.py
uv run --locked python scripts/check_links.py
```

The walk uses six equally probable nearest-neighbour hops on a triangular lattice of equivalent sites. The Nyquist plot illustrates an ideal parallel resistance and capacitance in series with the electrolyte resistance. The example uses 10 Ω for the electrolyte, 80 Ω for charge transfer and 125 µF for the double layer. The peak occurs at 100 rad/s.

</details>
