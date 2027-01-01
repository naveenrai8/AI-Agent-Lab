import inspect
import types

from typing import Any, Callable

def get_weather(city: str) -> str:
    """
    Get the weather data for the given city
    :param city:  name
    :return: weather data
    """
    return f"Its hot and humid in {city}"

def get_time(city: str, country: str = "India") -> str:

    """
    Get the time for the given city
    :param country: name of the country the city is in:
    :param city: name
    :return: time in str format
    """
    return f"Its {city} in {country}"

"""
Possible type of callable
Callable[..., Any]	Any number of arguments, any types, any return type
Callable[[Any], Any]	Exactly one argument of any type, any return type
Callable[[int], Any]	One integer argument, any return type
Callable[[int, str], Any]	Two arguments: integer and string
Callable[[], Any]	No arguments, any return type

custom_tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get today's weather of the city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city",
                    },
                },
                "required": ["city"],
                "additionalProperties": False,
            },
            "strict": True,
        },
    },
]
"""
def generate_tool_definition(func: Callable):
    signature = inspect.signature(func)
    print(inspect.getdoc(func))
    print(signature)
    params = signature.parameters
    print(params)

    tool_definition = {'type': 'object', 'properties': {}}
    # return {
    #     "type": "function",
    #     "name": func.__name__,
    #     "description": inspect.getdoc(func),
    #     "parameters": generate_schema(func),
    #     "strict": True
    # }

    for name, param in params.items():
        print(name)
        print(param.annotation)
        print(param.default)

class ToolParameters:
    type: str = "object"
    properties: dict = {}
    required: list[str] = []

class ToolFunction:
    name: str
    description: str
    parameters: ToolParameters
    strict: bool = True

class ToolClass:
    type: str = "function"
    function: ToolFunction




if __name__ == "__main__":
    generate_tool_definition(get_weather)
    print('\n\n')
    generate_tool_definition(get_time)
    print(get_time("paris", country="France"))