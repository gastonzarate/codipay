#!/bin/bash

# this script is runned when the docker container is built
# it imports the base database structure and create the database for the tests

set -e 
DATABASE_NAME="base"

echo "*** CREATING DATABASE ***"

# create default database
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" <<-EOSQL
  CREATE DATABASE "$DATABASE_NAME";
  CREATE USER docker PASSWORD 'docker';
  GRANT ALL PRIVILEGES ON DATABASE "$DATABASE_NAME" TO docker;
EOSQL

echo "*** DATABASE CREATED ***"
