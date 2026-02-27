import sys
from collections.abc import Callable
from functools import wraps
from typing import Any

import colorama

_colorama_initialised = False


def _colorama_init() -> None:
    global _colorama_initialised

    if _colorama_initialised:
        return

    colorama.init(autoreset=True)

    _colorama_initialised = True


def _format(message: Any) -> str:
    return str(message) or repr(message)


def print_error(message: Any, exit: bool = False) -> None:
    _colorama_init()
    print(f"{colorama.Fore.RED}{_format(message)}")

    if exit:
        sys.exit()


def print_muted(message: Any) -> None:
    _colorama_init()
    print(f"{colorama.Fore.LIGHTBLACK_EX}{_format(message)}")


def print_special(message: Any) -> None:
    _colorama_init()
    print(f"{colorama.Fore.CYAN}{_format(message)}")


def print_success(message: Any) -> None:
    _colorama_init()
    print(f"{colorama.Fore.GREEN}{_format(message)}")


def print_warning(message: Any) -> None:
    _colorama_init()
    print(f"{colorama.Fore.YELLOW}{_format(message)}")


def yes_or_no(question: str) -> bool:
    while True:
        match input(f"{question} [Y/N] ").strip().lower():
            case "y":
                return True
            case "n":
                return False

        print_error("Invalid answer")


def _attempt(function: Callable[[], Any], allow_retry: bool, allow_skip: bool) -> Any:
    while True:
        try:
            return function()

        except Exception as ex:
            print_warning(ex)

            if allow_retry and yes_or_no("Retry?"):
                continue

            if allow_skip and yes_or_no("Skip?"):
                return None

            raise


def retry(function: Callable[[], Any]) -> Any:
    return _attempt(function, allow_retry=True, allow_skip=False)


def skip(function: Callable[[], Any]) -> Any:
    return _attempt(function, allow_retry=False, allow_skip=True)


def retry_or_skip(function: Callable[[], Any]) -> Any:
    return _attempt(function, allow_retry=True, allow_skip=True)


def wrap_retry(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args, **kwargs):
        return retry(lambda: func(*args, **kwargs))

    return wrapper


def wrap_skip(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args, **kwargs):
        return skip(lambda: func(*args, **kwargs))

    return wrapper


def wrap_retry_or_skip(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args, **kwargs):
        return retry_or_skip(lambda: func(*args, **kwargs))

    return wrapper


def _main() -> None:
    print("Normal")

    print_error("Error")

    print_muted("Muted")

    print_special("Special")

    print_success("Success")

    print_warning("Warning")

    print("yes" if yes_or_no("Question?") else "no")

    retry_or_skip(lambda: 1 / 0)


if __name__ == "__main__":
    _main()
