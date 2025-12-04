"""
AI Classroom Assistant - Setup Verification Script
This script verifies that the project is correctly set up and ready to run.
"""

import os
import sys
import subprocess
from pathlib import Path


class ProjectVerifier:
    def __init__(self):
        self.project_dir = Path(__file__).parent
        self.issues = []
        self.warnings = []
        self.success_count = 0

    def print_header(self):
        print("\n" + "=" * 70)
        print("🧠 AI CLASSROOM ASSISTANT - SETUP VERIFICATION")
        print("=" * 70 + "\n")

    def check_directory_structure(self):
        """Verify all required directories exist."""
        print("📁 Checking Directory Structure...")

        required_dirs = [
            "data",
            "embeddings",
            "models",
            "output",
            "modules",
        ]

        for dir_name in required_dirs:
            dir_path = self.project_dir / dir_name
            if dir_path.exists():
                print(f"   ✅ {dir_name}/ exists")
                self.success_count += 1
            else:
                print(f"   ❌ {dir_name}/ is MISSING")
                self.issues.append(f"Missing directory: {dir_name}/")

        print()

    def check_core_files(self):
        """Verify all core files exist."""
        print("📄 Checking Core Files...")

        required_files = {
            "app.py": "Main Streamlit application",
            "requirements.txt": "Python dependencies",
            "README.md": "Project README",
            "SETUP_GUIDE.md": "Setup guide",
            "DEVELOPER_GUIDE.md": "Developer documentation",
            "QUICK_START.md": "Quick start guide",
            "MODEL_DOWNLOAD.md": "Model download instructions",
            ".gitignore": "Git ignore file",
        }

        for filename, description in required_files.items():
            file_path = self.project_dir / filename
            if file_path.exists():
                file_size = file_path.stat().st_size
                print(f"   ✅ {filename} ({file_size:,} bytes)")
                self.success_count += 1
            else:
                print(f"   ❌ {filename} is MISSING")
                self.issues.append(f"Missing file: {filename}")

        print()

    def check_modules(self):
        """Verify all module files exist."""
        print("📦 Checking Module Files...")

        required_modules = {
            "__init__.py": "Package initialization",
            "llama_model.py": "LLM interface",
            "pdf_extractor.py": "PDF processing",
            "vectorstore.py": "Vector database",
            "notes_generator.py": "Lecture notes",
            "quiz_generator.py": "Quiz generation",
            "homework_generator.py": "Homework materials",
            "rag_chatbot.py": "Q&A chatbot",
            "export_manager.py": "File export",
            "utils.py": "Utilities",
        }

        modules_dir = self.project_dir / "modules"
        for filename, description in required_modules.items():
            file_path = modules_dir / filename
            if file_path.exists():
                file_size = file_path.stat().st_size
                print(f"   ✅ {filename} ({file_size:,} bytes)")
                self.success_count += 1
            else:
                print(f"   ❌ {filename} is MISSING")
                self.issues.append(f"Missing module: {filename}")

        print()

    def check_model_file(self):
        """Check if Mistral model file exists."""
        print("🧠 Checking Model File...")

        model_path = self.project_dir / "models" / "mistral-7b-instruct-v0.1.Q4_K_M.gguf"

        if model_path.exists():
            model_size = model_path.stat().st_size / (1024 ** 3)  # Convert to GB
            print(f"   ✅ Model file found ({model_size:.2f} GB)")
            self.success_count += 1
        else:
            print(f"   ⚠️  Model file NOT found")
            self.warnings.append(
                "Model file not found. Download from: "
                "https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF"
            )

        print()

    def check_dependencies(self):
        """Check if required Python packages are installed."""
        print("📦 Checking Python Dependencies...")

        required_packages = {
            "streamlit": "Streamlit",
            "llama_cpp": "llama-cpp-python",
            "faiss": "FAISS",
            "sentence_transformers": "sentence-transformers",
            "PyPDF2": "PyPDF2",
            "docx": "python-docx",
            "reportlab": "reportlab",
            "pandas": "pandas",
            "numpy": "numpy",
            "nltk": "nltk",
        }

        missing_packages = []

        for import_name, package_name in required_packages.items():
            try:
                __import__(import_name)
                print(f"   ✅ {package_name}")
                self.success_count += 1
            except ImportError:
                print(f"   ❌ {package_name} NOT installed")
                missing_packages.append(package_name)

        if missing_packages:
            self.issues.append(
                f"Missing packages: {', '.join(missing_packages)}. "
                f"Run: pip install -r requirements.txt"
            )

        print()

    def check_python_version(self):
        """Check Python version."""
        print("🐍 Checking Python Version...")

        version = sys.version_info
        version_str = f"{version.major}.{version.minor}.{version.micro}"
        print(f"   Python: {version_str}")

        if version.major >= 3 and version.minor >= 8:
            print(f"   ✅ Python version is compatible")
            self.success_count += 1
        else:
            print(f"   ❌ Python 3.8+ required")
            self.issues.append(f"Python version {version_str} is too old. Need 3.8+")

        print()

    def print_summary(self):
        """Print verification summary."""
        print("=" * 70)
        print("📊 VERIFICATION SUMMARY")
        print("=" * 70 + "\n")

        print(f"✅ Checks Passed: {self.success_count}")

        if self.warnings:
            print(f"\n⚠️  Warnings: {len(self.warnings)}")
            for i, warning in enumerate(self.warnings, 1):
                print(f"   {i}. {warning}")

        if self.issues:
            print(f"\n❌ Issues Found: {len(self.issues)}")
            for i, issue in enumerate(self.issues, 1):
                print(f"   {i}. {issue}")
        else:
            print(f"\n✅ All checks passed! Project is ready to run.")

        print("\n" + "=" * 70)

    def print_next_steps(self):
        """Print next steps."""
        print("\n📋 NEXT STEPS:\n")

        if any("Model file" in issue for issue in self.issues + self.warnings):
            print("1. 📥 Download Model File")
            print("   - Go to: https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF")
            print("   - Download: mistral-7b-instruct-v0.1.Q4_K_M.gguf (~4GB)")
            print("   - Save to: models/mistral-7b-instruct-v0.1.Q4_K_M.gguf")
            print()

        if any("packages" in issue.lower() for issue in self.issues):
            print("2. 📦 Install Dependencies")
            print("   pip install -r requirements.txt")
            print()

        print("3. 🚀 Run the Application")
        print("   streamlit run app.py")
        print()

        print("4. 🌐 Open in Browser")
        print("   http://localhost:8501")
        print()

    def run_all_checks(self):
        """Run all verification checks."""
        self.print_header()
        self.check_directory_structure()
        self.check_core_files()
        self.check_modules()
        self.check_model_file()
        self.check_python_version()
        self.check_dependencies()
        self.print_summary()
        self.print_next_steps()

        # Return exit code
        return 0 if not self.issues else 1


def main():
    """Main entry point."""
    verifier = ProjectVerifier()
    exit_code = verifier.run_all_checks()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()

