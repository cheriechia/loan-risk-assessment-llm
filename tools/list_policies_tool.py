from crewai.tools import BaseTool
import os

class ListPoliciesTool(BaseTool):
    name: str = "ListFileTool"
    description: str = "List all PDF files inside the policies folder with full relative paths."

    folder_path: str = "policies"

    def _run(self):
        if not os.path.exists(self.folder_path):
            return f"Folder '{self.folder_path}' does not exist."

        files = [
            os.path.join(self.folder_path, f)
            for f in os.listdir(self.folder_path)
            if f.lower().endswith(".pdf")
        ]
        return files

    async def _arun(self):
        return self._run()