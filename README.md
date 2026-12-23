```
RMIT University Vietnam
COSC2539 Security in Computing and IT
Assignment 2 - Programming-based Security Project
Lecturer: Dr. Joshua Dwight
Student: Bao Nguyen Pham Gia - s4143691
```

# COSC2539 Assignment 2

Deliberately vulnerable web app to demonstrate four web attacks and its "fixes", probably.

This project uses a Python backend with the FastAPI framework and a Vue frontend.

## Setup and install

- It's recommended to run this on linux because of the shell injection code not tested on Windows.
- Install `uv` and `node`, as well as [Qalculate](https://qalculate.github.io/) for the shell injection demo
- For the backend:
  - Run `uv sync`, then `uv run db_init.py` to create the database for the SQL injection demo
  - Run `uv run fastapi dev` to start the backend.
- For the frontend:
  - In the `frontend` directory, run `npm i` then `npm run build`
  - Copy the `dist` directory to the root of the project so FastAPI can serve it.
