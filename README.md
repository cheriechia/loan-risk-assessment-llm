# Loan Risk Assessment with Generative AI

## Table of Contents

* [Assignment goal](#assignment-goal)
* [Prototype Flowchart](#prototype-flowchart)
* [File Structure](#file-structure)
* [How to use this code](#how-to-use-this-code)

## Assignment goal
To analyze the given loan risk assessment workflow, identify the pain points, and propose a GenAI-powered or agentic AI solution that can address these challenges — particularly around unstructured data interfaces, dynamic document retrieval, and multi-system orchestration.

## Prototype Flowchart
![flowchart](genAIflowchart.png)

## File Structure
![file structure](image.png)

## How to use this code
First, unzip everything into a new folder.

There are 3 parts to this section:
1. [Set up local environment](#set-up-local-environment)
2. [MistralAI API](#mistralai-api)
3. [Run code](#run-code)

### Set up local environment
#### 1. Install Miniconda

Miniconda is a lightweight distribution of Python that includes **conda**, an environment and package manager.
Skip this section if already installed.

##### Step 1.1: Download Miniconda

1. Go to the official Miniconda download page
2. Choose:

   * **Python 3.x** (recommended) (using 3.11)
   * Your operating system (Windows / macOS / Linux)
   * **64-bit** installer

##### Step 1.2: Install Miniconda

* Double-click the downloaded `.exe`
* Click **Next** → **I Agree**
* Select **Just Me** (recommended)
* Keep the default install location
* ✅ Check **“Add Miniconda to my PATH environment variable”** (important)
* Click **Install**

##### Step 1.3: Verify Installation

Open a **new terminal / Anaconda Prompt** and run:

```bash
conda --version
```

If you see a version number, Miniconda is installed correctly.

---

#### 2. Create a Conda Environment

A conda environment isolates your project dependencies from other projects.

##### Step 2.1: Navigate to Your Project Folder

In your terminal:

```bash
cd path/to/your/project
```

Example:

```bash
cd Documents/my_project
```

##### Step 2.2: Create the Environment

Replace `myenv` with a name for your environment:

```bash
conda create -n myenv python=3.11
```

When prompted, type `y` and press Enter.

##### Step 2.3: Activate the Environment

```bash
conda activate myenv
```

You should now see the environment name in your terminal:

```text
(myenv)
```


#### 3. Install Dependencies from requirements.txt

Make sure your `requirements.txt` file is in the **project root directory**.

##### Step 3.1: Upgrade pip (Recommended)

```bash
python -m pip install --upgrade pip
```

##### Step 3.2: Install Packages

```bash
pip install -r requirements.txt
```

This will install all required Python packages into the active conda environment.


#### 4. Verify Installation

You can verify installed packages with:

```bash
pip list
```

#### 5. Common Commands (Quick Reference)

##### Activate environment

```bash
conda activate myenv
```

##### Deactivate environment

```bash
conda deactivate
```

##### List environments

To check that your environment exists

```bash
conda env list
```

##### Remove an environment

```bash
conda remove -n myenv --all
```


#### 6. Using Conda Environment in VS Code (Optional)

1. Open the project folder in VS Code
2. Press `Ctrl + Shift + P` (or `Cmd + Shift + P` on macOS)
3. Search for **Python: Select Interpreter**
4. Choose the interpreter that includes your environment name (`myenv`)

VS Code will now use the correct environment.


#### 7. Troubleshooting

##### `conda` command not found

* Restart your terminal
* Reinstall Miniconda and ensure it is added to PATH

##### Package installation fails

* Ensure the environment is activated
* Try upgrading pip:

  ```bash
  python -m pip install --upgrade pip
  ```

#### 8. Recommended Workflow

```bash
conda activate myenv
pip install -r requirements.txt
python main.py
```

---

### MistralAI API
#### Create API key
Go to https://mistral.ai/, sign in or log in, and create your API key (API key -> Create new key)
Copy your API key to clipboard.

#### Create .env file
Follow these instructions exactly:

1. Open Notepad, add in this:
```bash
MISTRAL_API_KEY=API_KEY
```
2. Replace `API_KEY` with your API key.

3. Ctrl+S to save, for 'Save as type' choose 'All files (*.*)'

4. For file name, type in '.env'

5. Save in same directory as 'main.py'

### Run code
#### Option 1: Run locally without deployment

##### Step 1: Navigate to Your Project Folder
In your terminal:

```bash
cd path/to/your/project
```
#### Step 2: Modify your question manually
Go to main.py, manually change the 'question' variable to your question to the LLM.

#### Step 3: Run code
```bash
python main.py
```

#### Option 2: Simple deployment using Gradio
##### Step 1: Navigate to Your Project Folder
In your terminal:

```bash
cd path/to/your/project
```
#### Step 2: Run code
```bash
python app.py
```
Ctrl+click the local URL provided in the terminal.
#### Step 3: Type your question
Key in your question/prompt into the input box and receive your output.
