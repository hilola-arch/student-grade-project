# Retrieved Technical Documentation

---

Source: https://flask.palletsprojects.com/en/stable/quickstart/

r list from a view, it will be converted to a JSON response. @app . route ( "/me" ) def me_api (): user = get_current_user () return { "username" : user . username , "theme" : user . theme , "image" : url_for ( "user_image" , filename = user . image ), } @app . route ( "/users" ) def users_api (): users = get_all_users () return [ user . to_json () for user in users ] This is a shortcut to passing the data to the jsonify() function, which will serialize any supported
JSON data type. That means that all the data in the dict or list must be
JSON serializable. For complex types such as database models, you’ll want to use a
serialization library to convert the data to valid JSON types first.
There are many serialization libraries and Flask API extensions
maintained by the community that support more complex applications. Sessions ¶ In addition to the request object there is also a second object called session which allows you to store information specific to a
user from one request to the next.  This is implemented on top of cookies
for you and signs the cookies cryptographically.  What this means is that
the user could look at the contents of your cookie but not modify it,
unless they

---

Source: https://flask.palletsprojects.com/en/stable/quickstart/

 status value will override
the status code and headers can be a list or dictionary of
additional header values. If none of that works, Flask will assume the return value is a
valid WSGI application and convert that into a response object. If you want to get hold of the resulting response object inside the view
you can use the make_response() function. Imagine you have a view like this: from flask import render_template @app . errorhandler ( 404 ) def not_found ( error ): return render_template ( 'error.html' ), 404 You just need to wrap the return expression with make_response() and get the response object to modify it, then
return it: from flask import make_response @app . errorhandler ( 404 ) def not_found ( error ): resp = make_response ( render_template ( 'error.html' ), 404 ) resp . headers [ 'X-Something' ] = 'A value' return resp APIs with JSON ¶ A common response format when writing an API is JSON. It’s easy to get
started writing such an API with Flask. If you return a dict or list from a view, it will be converted to a JSON response. @app . route ( "/me" ) def me_api (): user = get_current_user () return { "username" : user . username , "theme" : user . theme , "image" :

---

Source: https://flask.palletsprojects.com/en/stable/quickstart/

' with app . test_request_context (): print ( url_for ( 'index' )) print ( url_for ( 'login' )) print ( url_for ( 'login' , next = '/' )) print ( url_for ( 'profile' , username = 'John Doe' )) /
/login
/login?next=/
/user/John%20Doe HTTP Methods ¶ Web applications use different HTTP methods when accessing URLs. You should
familiarize yourself with the HTTP methods as you work with Flask. By default,
a route only answers to GET requests. You can use the methods argument
of the route() decorator to handle different HTTP methods. from flask import request @app . route ( '/login' , methods = [ 'GET' , 'POST' ]) def login (): if request . method == 'POST' : return do_the_login () else : return show_the_login_form () The example above keeps all methods for the route within one function,
which can be useful if each part uses some common data. You can also separate views for different methods into different
functions. Flask provides a shortcut for decorating such routes with get() , post() , etc. for each
common HTTP method. @app . get ( '/login' ) def login_get (): return show_the_login_form () @app . post ( '/login' ) def login_post (): return do_the_login () If GET is present, Flask aut