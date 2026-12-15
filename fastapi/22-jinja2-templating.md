# Jinja2 – Python Templating Engine

## 1. What is Jinja2?

Jinja2 is a fast, extensible templating engine for Python.

It allows us to create dynamic HTML pages by combining HTML templates with data supplied by our Python application.

Instead of hardcoding data in HTML, we pass data from FastAPI to a Jinja template. Jinja uses that data to render the final HTML document.

**Example:**

- FastAPI provides Todo data.
- Jinja receives the data.
- The HTML template displays the Todo records dynamically.

## 2. How Jinja2 works

1. Create an HTML template.
2. Pass data from a FastAPI route.
3. Jinja combines the template and data.
4. FastAPI returns the rendered HTML page to the browser.

## 3. Installing dependencies

```bash
pip install jinja2
pip install aiofiles
```

- `jinja2`: Template engine used to render dynamic HTML.
- `aiofiles`: Supports asynchronous file operations and is commonly used for static file handling.

## 4. Project folder structure

```text
04-project4-todo/
│
├── main.py
│
├── templates/
│   ├── home.html
│   └── todos.html
│
└── static/
    └── css/
        └── style.css
```

- `templates/`: Stores HTML template files.
- `static/`: Stores CSS, JavaScript, and image files.

## 5. Configure Jinja2 in FastAPI

Import `Jinja2Templates` and `Request` in `main.py`.

```python
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(
    directory="04-project4-todo/templates"
)
```

Create a route to render the home page:

```python
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"request": request}
    )
```

**Important:** The request object must be included in the template context.

## 6. Create an HTML template

Create `templates/home.html`:

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Todo App</title>
</head>
<body>
    <h1>Welcome to My Todo App!</h1>
</body>
</html>
```

When the browser visits `/`, FastAPI renders `home.html` and returns the HTML.

## 7. Passing data from FastAPI to Jinja

In `main.py`:

```python
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "request": request,
            "title": "My Todo Application"
        }
    )
```

In `home.html`:

```html
<h1>{{ title }}</h1>
```

Jinja replaces `{{ title }}` with the value supplied by FastAPI.

## 8. Jinja2 syntax

Jinja uses three main types of delimiters:

| Syntax | Purpose |
|---|---|
| `{{ }}` | Display variables or expressions |
| `{% %}` | Execute statements and control structures |
| `{# #}` | Add comments |

### Variables

```html
<h1>{{ title }}</h1>
<p>{{ todo.title }}</p>
```

### For loop

```html
<ul>
    {% for todo in todos %}
        <li>{{ todo.title }}</li>
    {% endfor %}
</ul>
```

### If / Else

```html
{% if todos %}
    <p>You have Todo items.</p>
{% else %}
    <p>No Todo items found.</p>
{% endif %}
```

### Comments

```html
{# This is a Jinja comment #}
```

### Filters

Filters modify values before displaying them.

```html
{{ name | upper }}
{{ name | lower }}
{{ name | title }}
```

For example, `{{ "hello world" | upper }}` renders `HELLO WORLD`.

## 9. Configure static files (CSS)

In `main.py`:

```python
from fastapi.staticfiles import StaticFiles

app.mount(
    "/static",
    StaticFiles(directory="04-project4-todo/static"),
    name="static"
)
```

Reference the CSS file in `home.html`:

```html
<link
    rel="stylesheet"
    href="{{ url_for('static', path='/css/style.css') }}"
>
```

Create `static/css/style.css`:

```css
body {
    background: #FAFAFA;
    color: #333333;
    padding-top: 70px;
}

h1, h2, h3, h4, h5, h6 {
    color: #323232;
}

.main {
    background-color: #0E7688;
}

td {
    text-decoration: line-through;
}
```

## 10. Bootstrap CSS

Bootstrap can be included using a CDN. Add this inside the HTML `<head>`:

```html
<link
    href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css"
    rel="stylesheet"
>
```

This allows us to use Bootstrap classes such as:

```html
<div class="container">
    <h1 class="text-primary">My Todo App</h1>

    <button class="btn btn-success">
        Add Todo
    </button>
</div>
```

## 11. Jinja2 in our Todo application

We will use Jinja to:

- Render the Todo home page.
- Display Todo records from the database.
- Loop through Todo items.
- Use conditional statements to check whether a Todo is complete.
- Apply CSS and Bootstrap styling.
- Render dynamic HTML pages using FastAPI data.

## Key takeaway

**FastAPI handles backend logic and data. Jinja combines that data with HTML templates to generate dynamic web pages.**

### Official documentation

- [Jinja Introduction](https://jinja.palletsprojects.com/en/stable/intro/)
- [Jinja Template Designer Documentation](https://jinja.palletsprojects.com/en/stable/templates/)
- [FastAPI Templates](https://fastapi.tiangolo.com/advanced/templates/)
