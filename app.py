import json
import random

import dash_bootstrap_components as dbc
import xmltodict
import dash
from dash import Dash, html, dcc, Input, Output, State

app = Dash(__name__,
           external_stylesheets=[
               dbc.themes.BOOTSTRAP,
               "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"

           ],
           title="JSON ⇄ XML"
           )


# ------------------------------
# Random data generator
# ------------------------------
def generate_random_data():
    """
    Generates a random, coherent JSON or XML structure.
    Randomly chooses JSON or XML as output.
    Returns:
        (str, str) -> (output_text, format) where format is "json" or "xml"
    """
    library = {
        "library": {
            "name": random.choice(["Central Library", "City Library", "Community Library"]),
            "location": {
                "@city": random.choice(["New York", "London", "Paris", "Tokyo"]),
                "@state": random.choice(["NY", "LN", "IDF", "TK"])
            },
            "books": {"book": []},
            "members": {"member": []}
        }
    }

    for i in range(random.randint(1, 3)):
        book = {
            "@id": str(100 + i),
            "title": random.choice(["The Great Gatsby", "1984", "Pride and Prejudice", "Dune"]),
            "author": random.choice(["F. Scott Fitzgerald", "George Orwell", "Jane Austen", "Frank Herbert"]),
            "year": str(random.randint(1900, 2023)),
            "genres": {
                "genre": random.sample(["Fiction", "Classic", "Sci-Fi", "Dystopian", "Fantasy"], random.randint(1, 2))}
        }
        library["library"]["books"]["book"].append(book)

    for i in range(random.randint(1, 3)):
        member = {
            "@id": str(200 + i),
            "name": random.choice(["Alice Johnson", "Bob Smith", "Charlie Lee", "Diana King"]),
            "membership": {"@type": random.choice(["standard", "premium"])}
        }
        library["library"]["members"]["member"].append(member)

    output_format = random.choice(["json", "xml"])
    if output_format == "json":
        return json.dumps(library, indent=2), "json"
    else:
        return xmltodict.unparse(library, pretty=True), "xml"


# ------------------------------
# Conversion function
# ------------------------------
def convert_input(input_text, direction_hint=None):
    """
    Converts text between JSON and XML.
    direction_hint: "json" or "xml" to force conversion direction (optional)
    Returns: (converted_text, detected_format, error)
    """
    if not input_text.strip():
        return "", None, ""

    try:
        if direction_hint == "json":
            data = json.loads(input_text)
            return xmltodict.unparse(data, pretty=True), "json", ""
        elif direction_hint == "xml":
            data = xmltodict.parse(input_text)
            return json.dumps(data, indent=2), "xml", ""

        # auto-detect
        try:
            data = json.loads(input_text)
            return xmltodict.unparse(data, pretty=True), "json", ""
        except Exception:
            data = xmltodict.parse(input_text)
            return json.dumps(data, indent=2), "xml", ""

    except Exception as e:
        return "", None, str(e)


# ------------------------------
# Layout
# ------------------------------

navbar = dbc.Navbar(
    dbc.Container(
        [
            # Left: App Title
            dbc.NavbarBrand("JSON ⇄ XML", className="ms-2"),

            # Hamburger toggle for mobile
            dbc.NavbarToggler(id="navbar-toggler", n_clicks=0),

            # Collapsible menu items (right side)
            dbc.Collapse(
                dbc.Nav(
                    [
                        dbc.NavItem(dbc.NavLink("Home", href="#", className="nav-link")),
                        dbc.NavItem(dbc.NavLink("About", href="#", className="nav-link")),
                        dbc.NavItem(dbc.NavLink("GitHub", href="https://github.com/", target="_blank")),
                    ],
                    className="ms-auto",  # Push to right
                    navbar=True,
                ),
                id="navbar-collapse",
                is_open=False,
                navbar=True,
            ),
        ]
    ),
    color="dark",
    dark=True,
    sticky="top",

)
app.layout = html.Div(
    children=[
        navbar,
        dbc.Container(
            id="main-container",
            children=[
                html.H2("JSON ⇄ XML Converter", style={"textAlign": "center"}),

                dbc.Row(
                    children=[
                        dbc.Col(
                            [
                                dbc.Label("Input (XML or JSON)", className="label"),
                                dcc.Textarea(
                                    id="left-text",
                                    className="text-area",
                                    # style={"width": "100%", "height": "300px"},
                                    placeholder="Paste XML or JSON here..."
                                ),

                            ],
                            className="text-area-wrapper"
                            # style={"width": "48%", "display": "inline-block", "verticalAlign": "top"}
                        ),

                        dbc.Col([
                            dbc.Label("Converted Output", className="label"),
                            dcc.Textarea(
                                id="right-text",
                                className="text-area",
                                # style={"width": "100%", "height": "300px"},
                                placeholder="Converted output appears here..."
                            ),

                        ],
                            className="text-area-wrapper"
                            # style={"width": "48%", "display": "inline-block", "marginLeft": "4%",
                            #       "verticalAlign": "top"}
                        ),
                    ],
                    className="input-row"
                ),
                dbc.Row(
                    dbc.Col(
                        dbc.Button(
                            "Random Sample",
                            id="generate-btn",
                            n_clicks=0,
                            style={"marginTop": "10px", "padding": "6px 12px"},
                            color="dark",

                        ),
                        width=4,
                    )
                ),

                html.Div(id="error-message", style={"color": "red", "marginTop": "10px", "textAlign": "center"}),
            ],
            style={"padding": "20px"}
        )
    ],
    style={"font-family": "'Inter', sans-serif"}
)


# ------------------------------
# Callbacks
# ------------------------------
@app.callback(
    Output("left-text", "value"),
    Output("right-text", "value"),
    Output("error-message", "children"),
    Input("generate-btn", "n_clicks"),
    Input("left-text", "value"),
    Input("right-text", "value"),
    State("left-text", "value"),
    State("right-text", "value"),
)
def update_all(generate_clicks, left_value, right_value, left_state, right_state):
    ctx = dash.callback_context
    if not ctx.triggered:
        return left_value, right_value, ""

    trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]

    # Case 1: Generate random sample
    if trigger_id == "generate-btn":
        text, _ = generate_random_data()
        converted, _, error = convert_input(text)
        return text, converted, error

    # Case 2: User edited left textarea
    elif trigger_id == "left-text":
        converted, _, error = convert_input(left_value)
        return left_value, converted, error

    # Case 3: User edited right textarea
    elif trigger_id == "right-text":
        converted, _, error = convert_input(right_value)
        return converted, right_value, error

    return left_value, right_value, ""


@app.callback(
    Output("navbar-collapse", "is_open"),
    Input("navbar-toggler", "n_clicks"),
    State("navbar-collapse", "is_open"),
)
def toggle_navbar(n, is_open):
    if n:
        return not is_open
    return is_open


# ------------------------------
if __name__ == "__main__":
    app.run(debug=True)
