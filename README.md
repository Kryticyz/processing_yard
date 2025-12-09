A generic python project for executing processing pipelines.
Machines that work with this framework must satisfy the interface requirement.

The core of this project is the work order called a "Job".
Jobs are generated during pre planning and the project configuration file outlines the pipeline ordering.


### Example Job File
```Json
{
  "machine": {
    "name": "classifier",
    "config": {
      "api_key": "your_api_key_here",
      "threshold": 0.8
    }
  },
  "project": { // project specific configuration
    "plant_species": "name",
  }
  "status": "request", // or complete
  "report": {
    "log": [
      {
        "status": "success",
        "machine": "classifier",
        "message": "Image classified successfully"
      }
    ],
    "tailings": [
      {
        "machine": "classifier",
        "count": 0,
        "filenames": []
      }
    ]
  }
}
```

### Core Processing Architecture
![Architecture Diagram](./docs/processing-arch.drawio.png)

### Coordinator
A coordinator is a function that takes a job card and determines the next actionable step.

Common steps include generating the next Job card in a series, or marking the job card as complete.

### Factory
Factories take job cards and generate a machine that can complete the required processing

### Operator
An operator applies a machine to a set of data and updates the job card based on the results of that processing.

It passes this information on to the coordinator.
