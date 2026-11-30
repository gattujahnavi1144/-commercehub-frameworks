import time
 
class TimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
 
    def __call__(self, request):
        start = time.perf_counter()
        print("Django: Request received", request.path)
        response = self.get_response(request)
        elapsed = (time.perf_counter() - start) * 1000
        response["X-Process-Time-ms"] = f"{elapsed:.2f}"
        print(f"Django: Completed in {elapsed:.2f} ms")
        return response
