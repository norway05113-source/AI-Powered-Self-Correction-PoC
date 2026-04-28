from utils.logger import AgentLogger, print_separator
import traceback

class Coder:
    def __init__(self):
        self.logger = AgentLogger("Coder")
        self.generated_code = ""
    
    def write_code(self, requirements, previous_error=None):
        self.logger.debug(f"Writing code for requirements: {requirements}")
        
        if previous_error:
            self.logger.warning(f"Received error for correction: {previous_error[:100]}...")
            self.logger.info("Analyzing traceback to identify bug...")
        
        print_separator()
        
        coding_steps = [
            "Step 1: Understanding requirements and constraints",
            "Step 2: Designing the architecture",
            "Step 3: Writing the core implementation",
            "Step 4: Adding error handling",
            "Step 5: Reviewing code quality"
        ]
        
        if previous_error:
            coding_steps.insert(0, "Step 0: Analyzing previous error for correction")
        
        for step in coding_steps:
            self.logger.info(step)
        
        if previous_error and "NameError" in previous_error:
            self.logger.info("Detected NameError - fixing undefined variable")
            generated_code = self._generate_fixed_code(requirements)
        else:
            generated_code = self._generate_code(requirements)
        
        self.generated_code = generated_code
        self.logger.code(generated_code)
        self.logger.success("Code generation completed")
        print_separator()
        
        return generated_code
    
    def _generate_code(self, requirements):
        reqs = requirements.get('requirements', 'Unknown')
        components = ', '.join(requirements.get('key_components', []))
        
        code = '''\"\"\"
Implementation for: REQS_PLACEHOLDER

Key components: COMPONENTS_PLACEHOLDER
\"\"\"

def main():
    \"\"\"Main function to execute the task\"\"\"
    try:
        logger = setup_logging()
        processor = DataProcessor()
        
        result = processor.process()
        handle_results(result)
        
        return {"status": "success", "data": result}
    
    except Exception as e:
        logger.error("An error occurred: " + str(e))
        return {"status": "error", "message": str(e)}

def setup_logging():
    \"\"\"Setup logging configuration\"\"\"
    import logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger(__name__)

class DataProcessor:
    \"\"\"Data processing component\"\"\"
    
    def __init__(self):
        self.data = []
    
    def load_data(self, source):
        \"\"\"Load data from source\"\"\"
        self.data = [1, 2, 3, 4, 5]
        return self.data
    
    def process(self):
        \"\"\"Process the loaded data\"\"\"
        return [x * 2 for x in self.data]

def handle_results(results):
    \"\"\"Handle processing results\"\"\"
    print("Processed results: " + str(results))

if __name__ == "__main__":
    main()
'''
        code = code.replace('REQS_PLACEHOLDER', reqs)
        code = code.replace('COMPONENTS_PLACEHOLDER', components)
        return code
    
    def _generate_fixed_code(self, requirements):
        reqs = requirements.get('requirements', 'Unknown')
        
        code = '''\"\"\"
FIXED Implementation for: REQS_PLACEHOLDER

Bug fix: Resolved NameError by properly importing required modules
\"\"\"

import logging

def main():
    \"\"\"Main function to execute the task\"\"\"
    try:
        logger = setup_logging()
        processor = DataProcessor()
        
        result = processor.process()
        handle_results(result)
        
        return {"status": "success", "data": result}
    
    except Exception as e:
        logger.error("An error occurred: " + str(e))
        return {"status": "error", "message": str(e)}

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger(__name__)

class DataProcessor:
    def __init__(self):
        self.data = []
    
    def load_data(self, source):
        self.data = [1, 2, 3, 4, 5]
        return self.data
    
    def process(self):
        return [x * 2 for x in self.data]

def handle_results(results):
    print("Processed results: " + str(results))

if __name__ == "__main__":
    main()
'''
        code = code.replace('REQS_PLACEHOLDER', reqs)
        return code
    
    def execute_code(self, code):
        self.logger.debug("Executing generated code...")
        try:
            exec_namespace = {}
            exec(code, exec_namespace)
            
            if 'main' in exec_namespace:
                result = exec_namespace['main']()
                self.logger.success("Code executed successfully")
                return {"status": "success", "output": result}
            else:
                self.logger.warning("No main function found in code")
                return {"status": "warning", "output": "No main function"}
                
        except Exception as e:
            error_trace = traceback.format_exc()
            self.logger.error(f"Code execution failed: {str(e)}")
            return {"status": "error", "error": error_trace}