from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['POST'])
def chatbot(request):
    message = request.data.get('message', '').lower()

    if 'hello' in message or 'hi' in message:
        reply = "Hello! Welcome to Apple Store. How can I help you?"

    elif 'product' in message:
        reply = "We have different Apple products. Which product are you looking for?"

    elif 'price' in message:
        reply = "Please tell me the product name to check its price."

    elif 'order' in message:
        reply = "Please provide your order ID to check your order."

    elif 'thank' in message:
        reply = "You're welcome! Happy shopping."

    else:
        reply = "Sorry, I didn't understand. Please ask me about products, prices or orders."

    return Response({
        "reply": reply
    })


from django.shortcuts import render

# Create your views here.
