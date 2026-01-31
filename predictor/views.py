import pickle
import numpy as np
from django.shortcuts import render

import pickle
import numpy as np
from django.shortcuts import render

# Load the trained model
with open('predictor/gnb.pkl', 'rb') as f:
    model = pickle.load(f)

def predict(request):
    if request.method == "POST":
        fresh = float(request.POST.get('fresh', 0))
        milk = float(request.POST.get('milk', 0))
        grocery = float(request.POST.get('grocery', 0))
        frozen = float(request.POST.get('frozen', 0))
        detergents = float(request.POST.get('detergents', 0))
        delicassen = float(request.POST.get('delicassen', 0))

        features = np.array([[fresh, milk, grocery, frozen, detergents, delicassen]])
        prediction = model.predict(features)[0]

        customer_type = "Retail" if prediction == 1 else "Horeca"

        return render(request, 'predictor/index.html', {
            'prediction': customer_type
        })

    return render(request, 'predictor/index.html')
