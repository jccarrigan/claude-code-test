"""
Realistic Stack Usage Examples

This file demonstrates practical applications of stacks in real-world scenarios.
"""

# Example 1: Browser History Navigation
class BrowserHistory:
    """
    Simulates browser back/forward navigation using two stacks.
    The back stack stores previous pages, the forward stack stores pages to revisit.
    """
    def __init__(self, homepage):
        self.back_stack = []
        self.current_page = homepage
        self.forward_stack = []

    def visit(self, url):
        """Visit a new URL, clearing forward history"""
        self.back_stack.append(self.current_page)
        self.current_page = url
        self.forward_stack = []  # Clear forward history when visiting new page
        print(f"Visited: {url}")

    def back(self):
        """Navigate back to previous page"""
        if not self.back_stack:
            print("No pages to go back to")
            return self.current_page

        self.forward_stack.append(self.current_page)
        self.current_page = self.back_stack.pop()
        print(f"Back to: {self.current_page}")
        return self.current_page

    def forward(self):
        """Navigate forward to next page"""
        if not self.forward_stack:
            print("No pages to go forward to")
            return self.current_page

        self.back_stack.append(self.current_page)
        self.current_page = self.forward_stack.pop()
        print(f"Forward to: {self.current_page}")
        return self.current_page

    def current(self):
        return self.current_page


# Example 2: Text Editor Undo/Redo
class TextEditor:
    """
    Simple text editor with undo/redo functionality using stacks.
    Each action is stored as a state snapshot.
    """
    def __init__(self):
        self.text = ""
        self.undo_stack = []
        self.redo_stack = []

    def write(self, new_text):
        """Add text, saving current state for undo"""
        self.undo_stack.append(self.text)
        self.text += new_text
        self.redo_stack = []  # Clear redo stack on new action
        print(f"Current text: '{self.text}'")

    def delete(self, num_chars):
        """Delete characters from end, saving current state"""
        self.undo_stack.append(self.text)
        self.text = self.text[:-num_chars] if num_chars < len(self.text) else ""
        self.redo_stack = []
        print(f"Current text: '{self.text}'")

    def undo(self):
        """Undo last action"""
        if not self.undo_stack:
            print("Nothing to undo")
            return

        self.redo_stack.append(self.text)
        self.text = self.undo_stack.pop()
        print(f"After undo: '{self.text}'")

    def redo(self):
        """Redo previously undone action"""
        if not self.redo_stack:
            print("Nothing to redo")
            return

        self.undo_stack.append(self.text)
        self.text = self.redo_stack.pop()
        print(f"After redo: '{self.text}'")


# Example 3: Expression Evaluator (Postfix/RPN)
class ExpressionEvaluator:
    """
    Evaluates mathematical expressions in Reverse Polish Notation (RPN).
    Used in calculators and compilers. Stack-based evaluation is efficient.

    Example: "3 4 + 2 *" means (3 + 4) * 2 = 14
    """
    def __init__(self):
        self.stack = []

    def evaluate(self, expression):
        """Evaluate RPN expression"""
        self.stack = []
        tokens = expression.split()

        operators = {
            '+': lambda a, b: a + b,
            '-': lambda a, b: a - b,
            '*': lambda a, b: a * b,
            '/': lambda a, b: a / b
        }

        for token in tokens:
            if token in operators:
                if len(self.stack) < 2:
                    raise ValueError("Invalid expression")

                # Pop operands (note: order matters for - and /)
                b = self.stack.pop()
                a = self.stack.pop()
                result = operators[token](a, b)
                self.stack.append(result)
                print(f"  {a} {token} {b} = {result}")
            else:
                # It's a number
                self.stack.append(float(token))
                print(f"  Push: {token}")

        if len(self.stack) != 1:
            raise ValueError("Invalid expression")

        return self.stack[0]


# Example 4: Balanced Parentheses Checker
def is_balanced(expression):
    """
    Check if parentheses, brackets, and braces are balanced.
    Used in code editors, compilers, and syntax validators.
    """
    stack = []
    opening = {'(', '[', '{'}
    closing = {')', ']', '}'}
    pairs = {'(': ')', '[': ']', '{': '}'}

    for char in expression:
        if char in opening:
            stack.append(char)
        elif char in closing:
            if not stack:
                return False

            last_opening = stack.pop()
            if pairs[last_opening] != char:
                return False

    return len(stack) == 0  # All opening symbols should be closed


# Example 5: Function Call Stack Simulator
class CallStack:
    """
    Simulates how programming languages track function calls.
    Each function call pushes a frame onto the stack with local variables.
    """
    def __init__(self):
        self.stack = []

    def call_function(self, function_name, local_vars):
        """Push a new function call frame onto the stack"""
        frame = {
            'function': function_name,
            'locals': local_vars
        }
        self.stack.append(frame)
        print(f"Called {function_name} with locals: {local_vars}")
        self.print_stack()

    def return_from_function(self):
        """Pop the current function frame"""
        if not self.stack:
            print("Stack underflow - no function to return from!")
            return None

        frame = self.stack.pop()
        print(f"Returned from {frame['function']}")
        self.print_stack()
        return frame

    def print_stack(self):
        """Display current call stack"""
        print("  Call Stack:")
        for i, frame in enumerate(reversed(self.stack)):
            print(f"    {len(self.stack) - i}. {frame['function']}({frame['locals']})")
        if not self.stack:
            print("    (empty)")
        print()


# Demo functions
def demo_browser_history():
    print("=" * 60)
    print("DEMO 1: Browser History Navigation")
    print("=" * 60)

    browser = BrowserHistory("google.com")
    browser.visit("github.com")
    browser.visit("stackoverflow.com")
    browser.visit("reddit.com")
    print()

    browser.back()
    browser.back()
    print()

    browser.forward()
    print()

    browser.visit("python.org")  # This clears forward history
    browser.forward()  # Should show "no pages"
    print()


def demo_text_editor():
    print("=" * 60)
    print("DEMO 2: Text Editor Undo/Redo")
    print("=" * 60)

    editor = TextEditor()
    editor.write("Hello")
    editor.write(" World")
    editor.write("!")
    print()

    editor.undo()
    editor.undo()
    print()

    editor.redo()
    print()

    editor.write(" Everyone")
    print()


def demo_expression_evaluator():
    print("=" * 60)
    print("DEMO 3: RPN Expression Evaluator")
    print("=" * 60)

    evaluator = ExpressionEvaluator()

    expressions = [
        "3 4 +",           # 7
        "3 4 + 2 *",       # 14
        "15 7 1 1 + - /",  # 3
        "5 1 2 + 4 * + 3 -"  # 14
    ]

    for expr in expressions:
        print(f"\nExpression: {expr}")
        result = evaluator.evaluate(expr)
        print(f"Result: {result}\n")


def demo_balanced_parentheses():
    print("=" * 60)
    print("DEMO 4: Balanced Parentheses Checker")
    print("=" * 60)

    test_cases = [
        ("(hello)", True),
        ("([{}])", True),
        ("({[}])", False),
        ("((())", False),
        ("{[()]}", True),
        ("(]", False),
        ("", True)
    ]

    for expression, expected in test_cases:
        result = is_balanced(expression)
        status = "✓" if result == expected else "✗"
        print(f"{status} '{expression}' -> {result}")
    print()


def demo_call_stack():
    print("=" * 60)
    print("DEMO 5: Function Call Stack Simulator")
    print("=" * 60)

    call_stack = CallStack()

    # Simulate: main() calls processData() calls validate()
    call_stack.call_function("main", {"argc": 1})
    call_stack.call_function("processData", {"data": "[1,2,3]", "size": 3})
    call_stack.call_function("validate", {"value": 42})

    # Functions return
    call_stack.return_from_function()
    call_stack.return_from_function()
    call_stack.return_from_function()


if __name__ == "__main__":
    demo_browser_history()
    demo_text_editor()
    demo_expression_evaluator()
    demo_balanced_parentheses()
    demo_call_stack()

    print("=" * 60)
    print("All demos completed!")
    print("=" * 60)
