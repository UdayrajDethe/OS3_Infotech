# Architecture Notes

The frontend sends requests to the backend using `fetch`.

The backend has three main jobs:
1. accept user input
2. retrieve helpful notes from the knowledge base
3. generate a clear response

The same backend also provides a small automation endpoint that creates action items for the project.
