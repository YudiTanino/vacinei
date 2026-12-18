# Vacinei

A web application for vaccination scheduling and management, developed as a team project for the Information Systems course (PMR3304) at the University of São Paulo in 2021.

## Features

- Patient and healthcare worker registration.
- Vaccination appointment scheduling and cancellation.
- Vaccination center and time slot selection.
- Vaccine inventory management.
- Vaccination history and confirmation.
- REST API for accessing application data.

## Technologies

- Python
- Django
- Django REST Framework
- SQLite
- HTML and CSS

## Project Structure

| Directory | Description |
|---|---|
| `accounts/` | User registration and authentication |
| `agendamentos/` | Appointments, vaccination records and inventory management |
| `api/` | REST API endpoints and serializers |
| `homepage/` | Homepage and informational pages |
| `vacinei/` | Django project configuration |

## Project Status

This repository preserves an academic project originally developed in 2021. The original deployment is no longer maintained, and compatibility with current Python and Django versions has not been verified.

The application is intended for educational purposes only and should not be used with real patient data.

## My Contributions

- Implemented REST API endpoints using Django REST Framework and configured CORS.
- Developed appointment forms and views for listing and cancelling appointments.
- Implemented time slot availability by excluding booked time slots.
- Developed views for listing vaccination records.
- Contributed to frontend templates and vaccine information management.

## Contributors

- Ariel Lima Dallari Guerreiro
- Bruno Abdulklech Sorban
- Daniel Pascotto Costa
- Rafael Yudi Tanino