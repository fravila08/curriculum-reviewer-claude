# Module Folder Structure

This file is utilized to provide guidance for the folder structure of a curriculum module.

## Module

A module is a folder that holds the following:

### README.md

This file is meant to introduce what a student will learn while going through the module and link out to lessons while explicitly highliting key concepts that will be taught in the application. Use this as an example:

```md
# Back-End Development

![back-end](./resources/Django.png)

## What you will Learn

In this module you will build the back end of a real application: **your own version of the PokeAPI**, using Django, Django REST Framework, and PostgreSQL running together on Docker Compose. You will start with how relational databases work, structuring data with tables and constraints and retrieving it with queries. Then you will bring that knowledge into Django, turning Python classes into database tables with the ORM, migrations, and the admin portal, and protecting your data with tests, validators, and fixtures. From there you will send your data out as JSON with DRF serializers, connect your models with one-to-one, many-to-one, and many-to-many relationships, and expose everything through RESTful endpoints that you test with `APITestCase`. You will complete the full CRUD cycle for Pokémon, moves, and the connections between them, and then lock the API down with a custom `Trainer` user model, token authentication, and permissions, so that anyone can read but only logged-in trainers can change data. Finally, your server will start talking to other people's APIs: you will send requests with `requests`, learn why third-party calls belong on the server (CORS, caching, rate-limit control, payload filtering, and API keys), connect to the ExerciseDB with header keys and to the Noun Project with OAuth, and keep your secrets out of GitHub with a `.env` file. To finish, you will deploy your Pokédex API to **Render**: you will create a PostgreSQL database in the cloud, configure Django through environment variables and `dj-database-url`, swap the development server for **Gunicorn**, configure **CORS**, serve static files with **WhiteNoise**, and launch your containerized API on a public URL. By the end of this module you will be able to design, secure, test, extend, and deploy a production-minded API that reads, writes, and consumes data.

## Lessons

- [Lesson 1 - Relational Database Management Systems](./1-rdbms/README.md): Learn where data lives, how to structure it safely with tables and constraints, and how to retrieve it with queries.
- [Lesson 2 - Intro to Django ORM](./2-intro-to-django-orm/README.md): Containerize a Django project with a PostgreSQL database using Docker Compose, then turn Python classes into tables with models, migrations, the admin portal, and fixtures.
- [Lesson 3 - Validators and Serializers](./3-validators-and-serializers/README.md): Write Django tests, enforce good data with validators and `choices`, and translate between models and JSON with a DRF `ModelSerializer`.
- [Lesson 4 - Relationships & the Django Server](./4-associations-and-django-server/README.md): Connect models with one-to-one, many-to-one, and many-to-many relationships, then return a Pokémon together with its moves through nested serializers.
- [Lesson 5 - API Views & Testing](./5-api-views-and-testing/README.md): Follow a request through Django, build RESTful read-only endpoints with `APIView`, and test every endpoint and status code with `APITestCase`.
- [Lesson 6 - CRUD](./6-create-read-update-delete/README.md): Let clients create, update, and delete data with `POST`, `PUT`, `PATCH`, and `DELETE`, validated by your serializers.
- [Lesson 7 - User Authentication](./7-user-authentication/README.md): Compare Basic, Session, and Token authentication, build a `Trainer` user model with register, login, and logout endpoints, and protect every write endpoint.
- [Lesson 8 - Server Side API's](./8-server-side-apis/README.md): Send requests to third-party APIs from your server with `requests`, understand why they belong on the back end, authenticate with headers and OAuth, and keep secrets safe with `.env` files.
- [Lesson 9 - Deployment](./9-deployment/README.md): Put your API on the internet with Render, a cloud PostgreSQL database, and a production setup built on Gunicorn, CORS, WhiteNoise, and environment variables.

### Technologies

<p style="display:flex; justify-content:center; gap:16px; flex-wrap:wrap">
  <a href="https://www.python.org/doc/" target="_blank">
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  </a>
  <a href="https://docs.djangoproject.com" target="_blank">
    <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  </a>
  <a href="https://www.django-rest-framework.org" target="_blank">
    <img src="https://img.shields.io/badge/Django_REST_Framework-A30000?style=for-the-badge&logo=django&logoColor=white" alt="Django REST Framework">
  </a>
  <a href="https://www.postgresql.org/docs/" target="_blank">
    <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
  </a>
  <a href="https://docs.docker.com" target="_blank">
    <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
  </a>
  <a href="https://gunicorn.org/" target="_blank">
    <img src="https://img.shields.io/badge/Gunicorn-499848?style=for-the-badge&logo=gunicorn&logoColor=white" alt="Gunicorn">
  </a>
  <a href="https://render.com/docs" target="_blank">
    <img src="https://img.shields.io/badge/Render-000000?style=for-the-badge&logo=render&logoColor=white" alt="Render">
  </a>
  <a href="https://pokeapi.co/docs/v2" target="_blank">
    <img src="https://img.shields.io/badge/PokeAPI-EF5350?style=for-the-badge" alt="PokeAPI">
  </a>
  <a href="https://rapidapi.com/hub" target="_blank">
    <img src="https://img.shields.io/badge/RapidAPI-0055DA?style=for-the-badge&logo=rapid&logoColor=white" alt="RapidAPI">
  </a>
  <a href="https://api.thenounproject.com/getting_started.html" target="_blank">
    <img src="https://img.shields.io/badge/Noun_Project-000000?style=for-the-badge" alt="Noun Project">
  </a>
</p>

```

## Numbered Lesson Directories 

Each lesson directory holds the following files:

- README.md: An introduction file meant to introduce the content of the lesson, what students will gain by interacting with the lesson, links to the lectures as well as short descriptions, tlos (testable objectives), elos (elective objectices [concepts you should retain]), limit tlos and elos to no more than 5 each use this as an example:

```md
# API Views and Testing

## What are we trying to accomplish

In this module, we open our Django server to the outside world. Until now, our Pokédex data could only be reached by typing commands into a Django shell. Here, you will learn how a **client** and a **server** talk to each other over **HTTP**, using methods, status codes, headers, and bodies, and how to design **RESTful endpoints** with plural nouns, an `api/` prefix, and a version number. You will follow a request from the moment Django receives it, through the **middleware** and the URL resolver, until a **URL pattern** sends it to a view, and you will see how the response travels back out. You will write your first endpoints as simple function views with `HttpResponse` and `JsonResponse`, find their weaknesses, and refactor them into Django REST Framework **`APIView`** classes that return a **`Response`** with an explicit **status code**, organized into each app's own `urls.py` and `views.py` and connected with `include()`. From there, you will let a client ask for exactly one thing using **URL parameters** and path converters, handle requests for objects that don't exist with `get_object_or_404`, and build an endpoint that finds a Pokémon's move **through the Pokémon that owns it**. Along the way, you will **test** every endpoint with `APITestCase`, proving that each one accepts the request, returns the right data, and returns the right status code, including the `404`s. By the end of this module, your PokeAPI will have a home page and five read-only API endpoints that return Pokémon, moves, and a Pokémon's moves as JSON, backed by 37 passing tests.

---

## Lectures & Assignments

### Lectures

- [Lecture - Intro to RESTful APIs](./1-api-views.md)
- [Lecture - Expanding Endpoints and Views](./2-endpoints-and-testing.md)

### [Assignments](./assignments.md)

---

## Terminal Learning Objectives (TLO's) executable

* Explain how a client and a server communicate over HTTP
* Design RESTful endpoints for an API
* Route requests to views with `urlpatterns`, `path()`, and `include()`
* Create function views that return `HttpResponse` and `JsonResponse`
* Create class-based API views with DRF's `APIView`, `Response`, and status codes

---

## Enabling Learning Objectives (ELO's) enabling

* Describe the three jobs of a server: receive a request, implement logic, and respond
* Identify the parts of an HTTP request and response: method, path, headers, body, and status code
* Choose the right status code family (`2xx`, `3xx`, `4xx`, `5xx`) and recognize `200`, `201`, `204`, `301`, `400`, `403`, `404`, `405`, and `500`
* Explain what an endpoint is, and why REST uses plural nouns, an `api/` prefix, and a version number
* Describe what Django does with a request: build an `HttpRequest`, run the middleware, check `ALLOWED_HOSTS`, resolve `ROOT_URLCONF`, call the first matching view, and return a `404` when nothing matches

```

- 2 lessons: numbered in order of presentation of `1-<lesson-title>.md` & `2-<lesson-title>.md` with the following structure:

```md
# <Lecture Title>

## Introduction

[paragraph holding an introduction to the material and what you'll gain by learning the material]

## Lesson

### <Topics?>

#### <Sub-Topics?>

#### <Sub-Topics?>

### <Topics?>

#### <Sub-Topics?>

#### <Sub-Topics?>

### <Topics?>

#### <Sub-Topics?>

#### <Sub-Topics?>

## External Resources? (if any)

## Conclusion

## [Assignments](./assignments.md)
```

- finally 1 singular `assignments.md`. Please use the [assignments-structure.md](./assignments-structure.md) to understand the requirements for this.

