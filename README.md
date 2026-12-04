# Passengers Transportation Information System (PTIS)

A simple programming-logic and design project that demonstrates how a
digital system can help passengers find public transportation
information before travelling.

## Project Overview

The Passengers Transportation Information System (PTIS) is designed to
help passengers search for transport routes between two locations and
view the recorded fare for a matching route. The project focuses on
making basic journey information easier to access, especially for
students, workers, and people unfamiliar with a particular area.

## Problem Being Addressed

Passengers may have difficulty finding: - The correct pickup point. -
Available transport options and routes. - The expected or recorded fare
before travelling.

PTIS presents a simple way to search stored transport records using a
starting point and a destination.

## Main Features

-   **Route search:** Enter a starting point and destination.
-   **Input validation:** The system asks again if either location is
    left empty.
-   **Route matching:** Searches the stored route records for a matching
    journey.
-   **Fare display:** Shows the recorded fare when a matching route is
    found.
-   **No-result message:** Displays `No routes found` when there is no
    match.
-   **Repeat search:** Allows the passenger to search for another
    journey without restarting the program.

## How It Works

1.  The system displays a welcome message.
2.  The passenger enters a starting point and destination.
3.  The system checks that both inputs have been provided.
4.  It searches the stored route list.
5.  If a matching route is found, it displays the route and fare.
6.  If no match is found, it displays a message.
7.  The passenger can search again or exit.

## Sample Route Records

The assignment's pseudocode uses these example records:

  Starting point   Destination     Recorded fare
  ---------------- ------------- ---------------
  Lumley           Kissy                      10
  Wellington       Lumley                      8
  Kissy            Wellington                 12

These are sample values used in the project design, not verified current
transport fares.

## Programming Concepts Demonstrated

-   Input--Process--Output (IPO)
-   Variables and data types
-   Boolean values (`TRUE` and `FALSE`)
-   Sequence
-   Selection using `IF` statements
-   Repetition using `WHILE`, `FOR`, and `DO` loops
-   Input validation
-   Modular design

## Project Design Materials

The assignment includes: - Problem rationale and background -
Step-by-step algorithm - Pseudocode - Flowchart created with
Flowgorithm - Functional modules - Expected program outputs - Conclusion
and references

## Sustainable Development Goals

The project is aligned with: - **SDG 11 -- Sustainable Cities and
Communities:** supports access to useful transportation information. -
**SDG 9 -- Industry, Innovation and Infrastructure:** demonstrates the
use of technology to address a community information challenge.

## Tools and Technologies

-   **Python:** identified as the intended open-source programming
    language for future implementation.
-   **Flowgorithm:** used to design and test the flowchart and program
    logic.

> **Project status:** This repository describes the logic and design
> assignment. The assignment discusses a possible future Python
> implementation; it does not establish that a complete, deployed
> transport-information application is available.

## Future Improvements

Possible future development could include: - Adding more routes and
locations. - Recording pickup points. - Including additional transport
types. - Maintaining and regularly updating transport information.

## Author

**Daniel Borbor**

Principles of Programming Logic & Design\
Faculty of Information and Communication Technology

## References

1.  Cook, D. D. (2015). *Flowgorithm: Principles for teaching
    introductory programming using flowcharts*. American Society for
    Engineering Education. https://doi.org/10.18260/1-2-1153-54443
2.  Cook, D. (n.d.). *Flowgorithm: Flowchart programming language*.
    https://www.flowgorithm.org
3.  United Nations. (n.d.). *Goal 11: Sustainable Cities and
    Communities*. https://sdgs.un.org/goals/goal11
4.  United Nations. (n.d.). *Goal 9: Industry, Innovation and
    Infrastructure*. https://sdgs.un.org/goals/goal9
5.  Digital Public Goods Alliance. (n.d.). *The Digital Public Goods
    Standard*. https://digitalpublicgoods.net
