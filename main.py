import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_file_content import get_file_content, schema_get_file_content
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import schema_write_file, write_file
from prompts import system_prompt

functions_dict = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "run_python_file": run_python_file,
    "write_file": write_file,
}


def call_function(function_call_part: types.FunctionCall, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    kw = {"working_directory": os.path.relpath("./calculator")}
    if function_call_part.args is not None:
        kw.update(function_call_part.args)

    function_result = None
    response = {}
    if function_call_part.name is not None:
        function_name = function_call_part.name
        if function_name in functions_dict:
            function_result = functions_dict[function_name](**kw)
            response = {"result": function_result}
        else:
            response = {"error": f"Unknown function: {function_name}"}
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(name=function_name, response=response)
            ],
        )


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )
    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]
    try:
        for _ in range(20):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt
                ),
            )
            if response.candidates:
                for c in response.candidates:
                    if c.content:
                        messages.append(c.content)
            if (not response.function_calls) and response.text:
                print(response.text)
                break
            if args.verbose:
                print(f"User prompt: {args.prompt}")
                if response.usage_metadata is not None:
                    print(
                        f"Prompt tokens: {response.usage_metadata.prompt_token_count}"
                    )
                    print(
                        f"Response tokens: {response.usage_metadata.candidates_token_count}"
                    )
                else:
                    raise RuntimeError("failed API request")
            if response.function_calls is not None:
                for fcall in response.function_calls:
                    call_response = call_function(fcall, args.verbose)
                    if call_response:
                        parts_lst = []
                        if (
                            not call_response.parts
                            and not call_response.parts[0].function_response
                        ):
                            raise Exception("failed to return the response")
                        parts_lst.append(call_response.parts[0])
                        if args.verbose:
                            print(
                                f"-> {call_response.parts[0].function_response.response}"
                            )
                        messages.append(types.Content(role="user", parts=parts_lst))
            if response.text:
                print(response.text)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
