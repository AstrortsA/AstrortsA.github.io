---
title: Radio Reconstruction of Cosmic-Ray Air Showers
context: GRANDProto300
description: How does the choice of antennas affect which simulated air showers we can reconstruct?
weight: 10
featured: true
image: footprint.svg
alt: An idealised lateral profile and an elongated radio footprint sampled by a sparse array.
caption: "Schematic of a lateral profile and ground footprint. The dots mark illustrative antenna positions."
---
## From a radio pulse to a shower

When a high-energy cosmic ray hits the atmosphere, it initiates a cascade of secondary particles. Electrons and positrons in the shower produce a brief radio pulse. For a highly inclined shower, antennas kilometres apart can record the same event.

I participate in an undergraduate research project on data analysis for GRANDProto300 (GP300), a prototype radio array near Dunhuang, China. My work builds on the existing Radiominimalysis reconstruction framework. I am interested in how much information about a shower survives the steps from individual signals to an array-wide fit.

## Reconstructing direction and energy

The relative arrival times at different stations constrain the direction of the shower. At each station, integrating the squared electric field over the pulse gives the energy fluence, or energy per unit area.

The lateral distribution function describes how that fluence changes with distance from the shower axis. After accounting for geometry and the emission mechanisms, the fitted distribution can be used to estimate the energy in the electromagnetic component of the shower.

The project uses CoREAS and ZHAireS simulations for comparisons with known shower properties. Measured background waveforms serve a separate purpose, helping to identify interference and understand the noise environment.

## Which antennas enter the fit?

A cut expressed as a fraction of the strongest signal in an event can remove weak stations far from the shower axis. In a comparison using noise-free simulations with fixed geometry, the cut left fewer events with enough stations for a fit. The effect depended on the zenith angle.

This changes the population of showers being evaluated. A useful next test is to compare the same showers **and the same stations** across processing choices, then check the energy bias and the fraction of events retained together.

## Further reading

- [GRANDProto300](https://grand.cnrs.fr/overview/grandproto300/) — prototype array and science goals.
- Álvarez-Muñiz et al. (2020), [The Giant Radio Array for Neutrino Detection (GRAND): Science and Design](https://doi.org/10.1007/s11433-018-9385-7).
- Guelfand et al. (2025), [Reconstruction of inclined cosmic-ray properties with GRAND data](https://arxiv.org/abs/2507.04324).
