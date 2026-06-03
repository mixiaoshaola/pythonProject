import os
from abc import ABC, abstractmethod



class BaseAgent(ABC):
    tools = []
    def __init__(self,
        llm,
        context=None):

        self.llm = llm

        self.context = context

        if self.tools:
            self.llm_with_tools = (
                llm.bind_tools(self.tools)
            )
        else:
            self.llm_with_tools = llm
