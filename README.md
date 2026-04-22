# Smart Bus Route Optimization System

## Overview

This project presents a Smart Bus Route Optimization System developed using Python, Tkinter, MySQL, and Scikit-learn. It is designed to improve transportation efficiency by intelligently grouping bus stops and generating optimized travel routes. The system applies clustering and routing algorithms on real-world geographic coordinates to reduce total travel distance and time while considering practical constraints such as traffic conditions and bus capacity. The project demonstrates the application of data structures, machine learning, and algorithmic problem solving in a real-world transportation scenario.

## Features

### Route Optimization

The system uses K-Means clustering to divide bus stops into clusters, where each cluster represents a route assigned to a bus. Within each cluster, a Greedy Traveling Salesman approach is applied to determine an efficient visiting sequence of stops.

### Distance and Time Estimation

Distances between stops are calculated using the Haversine formula to ensure realistic geographic measurements. Travel time is estimated using configurable speed parameters along with stop delays, enabling simulation of different traffic conditions.

### Capacity Management

A capacity constraint mechanism ensures that each bus services a limited number of stops, preventing overload and maintaining realistic route allocation.

### Visualization

The system provides visual insights through scatter plots of clustered stops, where each color represents a different bus route. It also includes route visualization that shows optimized travel paths, improving interpretability and demonstrating the effectiveness of clustering.

### User Interface

A graphical user interface built using Tkinter allows users to interact with the system by adding predefined bus stops, selecting the number of buses, choosing traffic conditions, and running the optimization process dynamically.

## Tech Stack

The system is implemented using Python for core logic, Tkinter for the graphical user interface, MySQL for database management, Scikit-learn for K-Means clustering, and Matplotlib for visualization.

## Algorithms Used

### K-Means Clustering

Used to group nearby bus stops into clusters, reducing routing complexity and enabling efficient route assignment.

### Greedy Traveling Salesman Algorithm (TSP)

Used to determine an efficient path within each cluster by approximating the optimal visiting sequence.

### Haversine Formula

Used to calculate real-world distances between geographic coordinates, ensuring accurate spatial measurement.

## System Workflow

The system begins by fetching bus stop data from the MySQL database. The user then selects the number of buses and traffic conditions through the interface. K-Means clustering is applied to group the stops, followed by the Greedy TSP algorithm to determine optimized routes within each cluster. The system calculates total travel distance and time, visualizes the clustered routes, and displays final performance metrics such as distance, time, and number of buses used.

## Repository Structure

The project is organized with a main application file containing both GUI and logic, a requirements file for dependencies, and a README for documentation. A database folder contains SQL scripts for table creation and data insertion. A visuals folder optionally stores output images, and a docs folder may include a detailed project report.

## Setup Instructions

To run the project, clone the repository and navigate to the project directory. Install the required dependencies using the requirements file. Set up the MySQL database by creating the necessary database and tables, and insert the dataset using the provided SQL file. Once configured, execute the application using the Python main file.

## Output

The system generates clustered visualizations of bus stops and route maps showing optimized paths. It also provides total travel distance, estimated travel time, and the number of buses used.

## Project Highlights

This project demonstrates the integration of machine learning techniques with real-world problem solving. It showcases clustering and routing algorithms, geographic distance computation, and an interactive GUI-based system. The use of data visualization enhances analytical understanding and interpretability of results.

## Limitations

The Greedy TSP approach provides approximate solutions rather than optimal ones. Traffic conditions are simulated and do not reflect real-time data. Distance calculations are based on straight-line measurements rather than actual road networks. The system does not integrate with real-time map APIs.

## Future Improvements

Potential enhancements include integration with mapping services such as Google Maps or OpenStreetMap, incorporation of real-time traffic data, implementation of advanced optimization algorithms such as Genetic Algorithms or Ant Colony Optimization, development of a web-based interface, addition of multi-user support with authentication, and support for exporting reports in formats such as PDF or CSV.

## Use Case

This system can assist transportation planners, schools, and organizations in designing efficient bus routes, reducing fuel consumption, and improving scheduling efficiency.

## Academic Context

This project has been developed as part of an academic initiative to demonstrate the practical application of clustering algorithms, optimization techniques, and data visualization in solving real-world transportation problems. It reflects the integration of theoretical concepts with applied system development and is intended strictly for educational purposes.

## License

This project is intended for academic and educational use only.
