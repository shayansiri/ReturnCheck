# ReturnCheck

The first run took almost half an hour and still came back with an invalid path

So I checked what the Stanford arm had to do while it was sitting still

On the way back joint two needed about 201 newton meters at the last pose of mission one

The limit was 180

![Torque at both ends of each return](results.png)

## Why the endpoints matter

The arm starts and ends the return at rest with zero acceleration

The solver can move the middle of the path around all day without changing the torque at either end

That ruled out eight of the ten returns

Missions 2 and 6 cleared this check and both passed a separate check across 6001 samples in the original MATLAB simulation

## Try it

Open this folder in MATLAB and run

    runAudit

Run the checks with

    testAudit

The CSV has the mission number followed by the start and end torque for joint one and then joint two in newton meters

A negative margin tells you how far over the limit the arm went

The screen uses the same relative tolerance of one part in a hundred million as the simulation

## Scope

This is the endpoint check I pulled out of a larger simulation

It runs on saved torque samples and leaves the full trajectory solver out of the repo

## Rebuild the plot

Run this with Python 3 and open the results page in your browser

    python3 plot.py
