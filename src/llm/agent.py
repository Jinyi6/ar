from src.llm import ask, aask
import re

class Agent:
    def __init__(self, system: str, user: str, out_json: False) -> None:
        self.system = system
        self.user = user
        self.out_json = out_json

    def __fill_placeholders(self, **kwargs) -> tuple[str, str]:
        user = self.user.format(**kwargs)
        return user

    @staticmethod
    def extract_json(s: str):
        # ```json\n{...}\n``` 之间的内容
        json_str = re.search(r"```json\n(.*?)\n```", s, re.DOTALL)
        if json_str:
            return json_str.group(1)

    def ask(self, **kwargs) -> str:
        user = self.__fill_placeholders(**kwargs)
        message = [
            {"role": "system", "content": self.system},
            {"role": "user", "content": user},
        ]
        while True:
            response = ask(message)
            if self.out_json:
                try:
                    return eval(self.extract_json(response))
                except:
                    print(f"Invalid JSON:\n{response}")
            else:
                return response

    async def aask(self, **kwargs) -> str:
        user = self.__fill_placeholders(**kwargs)
        message = [
            {"role": "system", "content": self.system},
            {"role": "user", "content": user},
        ]
        while True:
            response = await aask(message)
            if self.out_json:
                try:
                    return eval(self.extract_json(response))
                except:
                    print(f"Invalid JSON:\n{response}")
            else:
                return response


def fill_placeholder(s: str, placeholder: dict) -> str:
    for k, v in placeholder.items():
        s = s.replace("{{" + k + "}}", v)
    return s