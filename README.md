# Trip Reservation System

## Project Overview
The Trip Reservation System is a web application that allows passengers to reserve bus seats and administrators to manage reservations. The application uses a SQLite database to store reservation and administrator information.

This application was developed for the IT-4320 final project.

## Technologies Used
- Python
- Flask
- SQLAlchemy
- SQLite
- HTML
- Docker
- GitHub
- Jira

## Features


### Customer
- View a seating chart containing 48 seats.
- View available and reserved seats.
- Reserve a seat using a first and last name.
- Receive a unique reservation code.
- Prevent duplicate seat reservations.
- Display error messages for invalid inputs.

### Administrator
- Log in using administrator credentials.
- View the seating chart.
- View all existing reservations.
- View total sales.
- Delete reservations.
- Automatically update seat availability and total sales.
- Log out of the administrator dashboard.

## Seat Pricing

| Column | Price |
|--------|-------|
| A | $100 |
| B | $75 |
| C | $50 |
| D | $100 |

The bus contains 12 rows with four seats per row, for a total of 48 seats.

## Requirements
- Docker Desktop
- Git
- The provided reservations.db database file

## Installation and Setup

1. Clone the repository:

       git clone https://github.com/dylanpeel3/Trip-Reservation-System.git

2. Navigate to the project directory:

       cd Trip-Reservation-System

3. Extract the database from the final project data files provided in Canvas.

4. Place reservations.db in the root project directory alongside app.py and compose.yaml.

5. Start Docker Desktop.

6. Build and launch the application:

       docker compose up --build

7. Open the application in a web browser:

       http://localhost:5001

## Stopping the Application

Press Ctrl+C in the terminal, then run:

    docker compose down

## Testing

The following functionality was manually tested:

- Customer reservation creation
- Duplicate reservation prevention
- Form input validation
- Reservation code generation
- Administrator authentication
- Reservation deletion
- Total sales calculations
- Seating chart updates
- Main menu navigation
- Unauthorized dashboard access prevention
- Docker build and startup
- Database persistence after container recreation

## Project Management

Jira was used to organize sprint tasks, track development progress, and document testing results. GitHub was used for version control and collaborative development.