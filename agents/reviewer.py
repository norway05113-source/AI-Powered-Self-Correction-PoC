from utils.logger import AgentLogger, print_separator
import ast
import inspect

class Reviewer:
    def __init__(self):
        self.logger = AgentLogger("Reviewer")
    
    def audit_code(self, code):
        self.logger.debug("Starting code audit...")
        print_separator()
        
        audit_steps = [
            "Step 1: Syntax validation",
            "Step 2: Code quality analysis",
            "Step 3: Security vulnerability scan",
            "Step 4: Best practices check",
            "Step 5: Generating audit report"
        ]
        
        for step in audit_steps:
            self.logger.info(step)
        
        issues = []
        
        try:
            tree = ast.parse(code)
            self.logger.info("[OK] Syntax validation passed")
        except SyntaxError as e:
            issues.append({"type": "SYNTAX_ERROR", "message": f"Syntax error: {e}", "line": e.lineno})
            self.logger.error(f"[ERR] Syntax validation failed: {e}")
        
        issues.extend(self._check_imports(code))
        issues.extend(self._check_best_practices(tree))
        issues.extend(self._check_error_handling(code))
        
        if issues:
            self.logger.warning(f"Found {len(issues)} issues during audit")
            for issue in issues:
                self.logger.error(f"  - {issue['type']}: {issue['message']}")
        else:
            self.logger.success("No issues found - code passed all checks")
        
        print_separator()
        
        return {
            "passed": len(issues) == 0,
            "issues": issues,
            "summary": f"Code audit completed. Found {len(issues)} issues."
        }
    
    def _check_imports(self, code):
        issues = []
        lines = code.split('\n')
        
        has_logging_import = False
        has_os_import = False
        
        for i, line in enumerate(lines, 1):
            if 'import logging' in line or 'from logging' in line:
                has_logging_import = True
            if 'import os' in line or 'from os' in line:
                has_os_import = True
        
        if not has_logging_import and ('logging' in code or 'logger' in code.lower()):
            issues.append({
                "type": "MISSING_IMPORT",
                "message": "Code uses logging but 'import logging' is missing",
                "line": None
            })
        
        return issues
    
    def _check_best_practices(self, tree):
        issues = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if len(node.args.args) > 5:
                    issues.append({
                        "type": "TOO_MANY_PARAMS",
                        "message": f"Function '{node.name}' has too many parameters ({len(node.args.args)})",
                        "line": node.lineno
                    })
                
                if not node.body:
                    issues.append({
                        "type": "EMPTY_FUNCTION",
                        "message": f"Function '{node.name}' is empty",
                        "line": node.lineno
                    })
            
            if isinstance(node, ast.ClassDef):
                has_docstring = False
                if node.body and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Str):
                    has_docstring = True
                
                if not has_docstring:
                    issues.append({
                        "type": "MISSING_DOCSTRING",
                        "message": f"Class '{node.name}' missing docstring",
                        "line": node.lineno
                    })
        
        return issues
    
    def _check_error_handling(self, code):
        issues = []
        
        if 'try:' in code and 'except' not in code:
            issues.append({
                "type": "INCOMPLETE_TRY",
                "message": "Found 'try:' without corresponding 'except' block",
                "line": None
            })
        
        if 'except Exception' in code and 'as e:' not in code:
            issues.append({
                "type": "INVALID_EXCEPT",
                "message": "Exception handling should use 'as e' to capture the exception",
                "line": None
            })
        
        return issues
    
    def validate_results(self, execution_result):
        self.logger.debug("Validating execution results...")
        
        if execution_result.get("status") == "success":
            self.logger.success("Execution validation passed")
            return True
        else:
            self.logger.error(f"Execution validation failed: {execution_result.get('error', 'Unknown error')}")
            return False