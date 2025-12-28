import sympy as sp

def solveDefIntegral(expression, lowerLim, upperLim):
    try:
        # add multiplication sign
        expression = expression.replace(' x', '*x')
        
        # expression and variable
        expr = sp.sympify(expression)
        x = sp.symbols('x')  # variable always x
        
        # calculate definite integral
        defIntegral = sp.integrate(expr, (x, lowerLim, upperLim))
        
        return defIntegral
    except Exception as e:
        return f"Error: {str(e)}"


# functions
print("Functions - one per line, press Enter twice to finish:") # eg, x**2, 2*x
functions = []
while True:
    line = input()
    if line.strip() == "":
        break
    functions.append(line.strip())

# lower limits
print("Lower limits - one per line, press Enter twice to finish:") # eg, 0, 1
lowerLim = []
while True:
    line = input()
    if line.strip() == "":
        break
    lowerLim.append(float(line.strip()))

# upper limits
print("Upper limits - one per line, press Enter twice to finish:") # eg, 4, 6
upperLim = []
while True:
    line = input()
    if line.strip() == "":
        break
    upperLim.append(float(line.strip()))

# solve definite integral
results = []
for i in range(len(functions)):
    expr = functions[i]
    lowerLim = lowerLim[i]
    upperLim = upperLim[i]
    
    result = solveDefIntegral(expr, lowerLim, upperLim)
    results.append(result)

# print results
for i in results:
    print(i)