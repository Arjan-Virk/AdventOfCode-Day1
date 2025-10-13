import json
import logging

# Set up logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Advent of Code 2023 Day 1 test input (from your original code)
test_input = """1abc2
pqr3stu8vwx
a1b2c3d4e5f
treb7uchet"""

# Lambda function as requested (from your original code)
get_and_log_test_input = lambda: (print(test_input), test_input)[1]

def sum_calibration_values(input_text):
    """
    Calculate the sum of calibration values from the input text.
    Each line's calibration value is formed by combining the first and last digit.
    """
    total = 0
    for line in input_text.strip().split('\n'):
        digits = [c for c in line if c.isdigit()]
        if digits:
            value = int(digits[0] + digits[-1])
            total += value
            logger.info(f"Line: '{line}' -> Digits: {digits} -> Value: {value}")
    
    logger.info(f"Total calibration value: {total}")
    return total

# Additional test cases (from your original code)
extra_tests = [
    ("abc123xyz", 13),      # first: 1, last: 3 -> 13
    ("7abc8def9", 79),      # first: 7, last: 9 -> 79
    ("no_digits_here", 0),  # no digits, should be ignored or return 0
    ("5", 55),              # only one digit, first and last are the same -> 55
    ("a2b3c4d5e", 25),      # first: 2, last: 5 -> 25
    ("x9y8z7", 97),         # first: 9, last: 7 -> 97
]

def run_extra_tests():
    """Run additional test cases and return results."""
    results = []
    logger.info("Running extra tests:")
    
    for line, expected in extra_tests:
        result = sum_calibration_values(line)
        test_passed = result == expected
        results.append({
            "input": line,
            "expected": expected,
            "actual": result,
            "passed": test_passed
        })
        logger.info(f"Input: {line!r} | Expected: {expected} | Got: {result} | {'PASS' if test_passed else 'FAIL'}")
    
    return results

def lambda_handler(event, context):
    """
    AWS Lambda handler function for Advent of Code Day 1 solution.
    
    Expected event format:
    {
        "action": "solve" | "test" | "run_tests",
        "input": "optional custom input text"
    }
    """
    try:
        logger.info(f"Received event: {json.dumps(event)}")
        
        # Get action from event, default to 'solve'
        action = event.get('action', 'solve')
        
        if action == 'test':
            # Return the test input
            test_data = get_and_log_test_input()
            return {
                'statusCode': 200,
                'body': json.dumps({
                    'action': 'test',
                    'test_input': test_data,
                    'message': 'Test input retrieved successfully'
                })
            }
            
        elif action == 'run_tests':
            # Run the extra test cases
            test_results = run_extra_tests()
            passed_count = sum(1 for result in test_results if result['passed'])
            
            return {
                'statusCode': 200,
                'body': json.dumps({
                    'action': 'run_tests',
                    'results': test_results,
                    'summary': f"{passed_count}/{len(test_results)} tests passed"
                })
            }
            
        elif action == 'solve':
            # Solve the calibration problem
            input_text = event.get('input', test_input)
            
            if not input_text:
                return {
                    'statusCode': 400,
                    'body': json.dumps({
                        'error': 'No input provided'
                    })
                }
            
            result = sum_calibration_values(input_text)
            
            return {
                'statusCode': 200,
                'body': json.dumps({
                    'action': 'solve',
                    'input_lines': len(input_text.strip().split('\n')),
                    'calibration_sum': result,
                    'message': f'Successfully calculated calibration sum: {result}'
                })
            }
            
        else:
            return {
                'statusCode': 400,
                'body': json.dumps({
                    'error': f'Unknown action: {action}. Supported actions: solve, test, run_tests'
                })
            }
            
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': 'Internal server error',
                'message': str(e)
            })
        }

# For local testing
if __name__ == "__main__":
    # Test the lambda handler locally
    test_events = [
        {'action': 'solve'},
        {'action': 'test'},
        {'action': 'run_tests'}
    ]
    
    for i, test_event in enumerate(test_events):
        print(f"\n--- Test {i+1}: {test_event} ---")
        response = lambda_handler(test_event, None)
        print(f"Response: {json.dumps(response, indent=2)}")
