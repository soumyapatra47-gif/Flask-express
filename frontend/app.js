const express = require("express");
const path = require("path");

const app = express();

const PORT = process.env.PORT || 3000;

// Flask backend URL
const FLASK_API_URL = 
    process.env.FLASK_API_URL || "https://127.0.0.1:5000";

app.use(express.json());

app.use(express.static(path.join(__dirname, "public")));

// Home endpoint
app.get("/api/health", (req, res) => {
    res.json({
        status: "healthy",
        service: "express-frontend",
        port: PORT,
        timestamp: new Data().toISOString()
    });
});

//Check Flask backend connectivity
app.get("/api/backend-health", async (req, res) => {
    try {
        const response = await fetch(
            `${FLASK_API_URL}/api/health`
        );

        const data = await response.json();

        res.status(response.status).json({
            frontend: "healthy",
            backend: data
        });

    } catch (error) {
        res.status(503).json({
            status: "unavailable",
            message: "Unable to connect to Flask backend",
            error: error.message
        });
    }
});

// Get all tasks from Flask
app.get("/api/tasks", async (req, res) => {
    try {
        const response = await fetch(
            `${FLASK_API_URL}/api/tasks`
        );

        const data = await response.json();

        res.status(response.status).json(data);

    } catch (error) {
        res.status(503).json({
            error: "Flask backend unavailable"
        });
    }
});

// Create a task through Flask
app.post("/api/tasks", async (req, res) => {
    try {
        const response = await fetch(
            `${FLASK_API_URL}/api/tasks`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(req.body)
            }
        );

        const data = await response.json();

        res.status(response.status).json(data);

    } catch (error) {
        res.status(503).json({
            error: "Unable to create task",
            details: error.message
        });
    }
});

// Get a particular task
app.get("/api/tasks/:id", async (req, res) => {
    try {
        const response = await fetch(
            `${FLASK_API_URL}/api/tasks/${req.params.id}`
        );

        const data = await response.json();
        
        res.status(response.status).json(data);

    } catch (error) {
        res.status(503).json({
            error: "Unable to retrieve task"
        });
    }
});

// Update a task
app.put("/api/tasks/:id", async (req, res) => {
    try {
        const response = await fetch(
            `${FLASK_API_URL}/api/tasks/${req.params.id}`,
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(req.body)
            }
        );

        const data = await response.json();

        res.status(response.status).json(data);

    } catch (error) {
        res.status(503).json({
            error: "Unable to update task"
        });
    }
});

// Delete a task
app.delete("/api/tasks/:id", async (req, res) => {
    try {
        const response = await fetch(
            `${FLASK_API_URL}/api/tasks/${req.params.id}`,
            {
                method: "DELETE"
            }
        );

        const data = await response.json();

        res.status(response.status).json(data);

    } catch (error) {
        res.status(503).json({
            error: "Unable to delete task"
        });
    }
});

// Start Express server
app.listen(PORT, "0.0.0.0", () => {
    console.log(`Express server running on port ${PORT}`);
    console.log(`Flask backend URL: ${FLASK_API_URL}`);
});
