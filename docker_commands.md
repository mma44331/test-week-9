# Docker Commands

Fill in the Docker commands you used to complete the test.

## Volume

### Create the volume
 docker volume create fastapi_db 
```bash

```

### Seed the volume (via Docker Desktop)
 docker run --rm  -v fastapi-db:/data  -v ${pwd}/db/:/temp1 alpine cp   /temp1/shopping_list.json  /data      
```bash

```

## Server 1

### Build the image
 docker build -t shopping-server1:v1 .  
```bash

```

### Run the container
 docker run -p 8000:8000 --mount source=fastapi_db,target=/app/db fastapi-app
```bash

```

## Server 2

### Build the image
 docker build -t shopping-server2:v1 .  

```bash

```

### Run the container
docker run -p 8080:8000 --mount source=fastapi_db,target=/app/db fastapi-app
```bash

```

