---
title: Designing a PCB with EasyEDA
description: 
date: 2019-12-29
lastmod: 2019-12-29
slug: diseno_de_un_pcb_con_easyeda
image: "/covers/software.png"
tags:
  - easyeda
  - pcb
categories:
  - Software
---




Here we will explain how to design a circuit in order to make a PCB using the toner transfer method. This method consists of printing the circuit on photo paper to then iron it onto a copper board, and afterwards using an acid to remove the leftover copper. We will assume the circuit has already been designed and the PCB already created.



# Checking the schematic


It is recommended to do a series of checks on the schematic to prevent possible errors; these are the following:

- Zoom in to check that all the connections are made correctly.
- If there are unused pins, mark them as "not used".
- Label the wires to make reviewing the PCB afterwards easier.






# Checking the PCB

Checking the PCB is mandatory before printing it, since a mistake at this stage would mean losing hours of work.


- Check that the PCB autorouting was done correctly.
- Check that all the lines have angles of 45° at most, fixing any that have 90° angles, since that is not recommended.
- Regenerate the ground layer, in case any change has been made.
- Check there are no errors in the PCB; this can be checked in Design manager > DRC Errors.
- Change the component hole sizes following the table below. This is because, although the schematic shows the correct hole size, when making the PCB at home it is recommended to change them to make drilling the holes with the bit easier.


Component | Original hole | Optimal hole
--------|---------|----------
1/8W components | 0.8mm | 0.6mm
TO-92 packages | 0.8mm | 0.6mm
DIP-8 packages | 0.8mm | 0.6mm
1/4W components | 1mm | 0.8mm
Small relays | 1mm | 0.8mm
Large relays |  | 
Connectors |  | 1mm







# Exporting the PCB


When exporting, the PCB design has to be taken into account: if the PCB was made on the top layer (not recommended) it will be necessary to export it mirrored; in our case we will assume the wiring was designed on the bottom layer and the top layer only has the component silkscreen, so it does not need to be exported mirrored.

The export would be in PDF format and the layers to export are the following:


|Layers|
|----|
|Bottom layer|
|Board outline|
|Multi-Layer|
|Hole|


As a recommendation, use the local computer as the engine, since it takes much less time than generating the PDF on the server.

Below we can see an image of the export window:

![easy](/images/2019/export_easueda.png)



# Printing the PCB



To print on photo paper it is recommended to follow these recommendations:


- Clean the printer heads, since the image needs to be precise.
- Set the printer to use A6 paper, so that paper can also be used for other prints.
- Set the paper as thick, so it heats the paper more and gives a better print.
- Set the resolution to high (1200 Res)
