FROM codi0/ubuntu-base:1.6

# Install python and pip
ADD ./web/base.txt/requirements.txt /tmp/requirements.txt

# Install dependencies
RUN pip install -r base.txt

# Add our code
ADD ./web /opt/webapp/
WORKDIR /opt/webapp

# Expose is NOT supported by Heroku
# EXPOSE 5000 		

# Run the image as a non-root user
RUN adduser -D myuser
USER myuser

# Run the app.  CMD is required to run on Heroku
# $PORT is set by Heroku			
CMD gunicorn --bind 0.0.0.0:$PORT wsgi 

