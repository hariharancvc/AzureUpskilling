import azure.functions as func
import logging
app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)
@app.route(route="httpGreeting", methods=["GET", "POST"])

def httpGreeting(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')
    # Look for 'name' in the URL query string (?name=Alex) or JSON body
    name = req.params.get('name')
    if not name:
        try:
            req_body = req.get_json()
        except ValueError:
            req_body = None
    if req_body:
        name = req_body.get('name')
    if name:
        return func.HttpResponse(f"Hello, {name}! Welcome to Azure Functions in Python.")
    else:
        return func.HttpResponse("Please pass a name on the query string or in the request body.", status_code=400)