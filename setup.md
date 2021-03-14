### Infra setup
- Create AWS instance 2 vCpu and 4gb RAM. If you are using other provider create a ubuntu instance and give it root
  access.
- Crate a 50 GB volume
- Attach the volume with the instance. Mount on `/mnt/storage1`


### Project Setup
- cd /opt
- sudo mkdir /opt/urbanpiper
- cd urbanpiper
- sudo chown -R ubuntu:ubuntu urbanpiper/
- cd urbanpiper
- mkdir logs
- Add server ssh key in GH deploy key
- git clone git@github.com:urbanpiper/taskflow.git
- Change Env variables in your project folder accordingly
- To generate fernet key
```python
# To generate fernet key
from cryptography.fernet import Fernet
fernet_key= Fernet.generate_key()
print(fernet_key.decode())
```


- sudo apt update
- sudo apt -y upgrade
- python3 -V
- sudo apt install -y python3-pip
- sudo apt install build-essential libssl-dev libffi-dev python3-dev\
                 default-libmysqlclient-dev
- sudo apt install -y python3-venv
- python3.6 -m venv venv


####  Mysql Setup
- To remove
    - sudo apt-get purge mysql*
    - sudo apt-get autoremove
    - sudo apt-get autoclean
    - sudo apt-get dist-upgrade

- Install
    - sudo apt update
    - sudo apt install mysql-server

- Configure
    - sudo mysql_secure_installation
        - When asking for password give a valid password and remember that.
        - Here select all default options.

    - mysqld --initialize
        - to initialize data directory. This is will throw error if already initialized. Don't worry about that.

    - To authenticate using root user.
        - sudo mysql
        - `SELECT user,authentication_string,plugin,host FROM mysql.user;`
            - Here you will see root user is using - auth_socket plug in.
        - `ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'password';`
        - `FLUSH PRIVILEGES;`
            - To reload the grant tables and put new changes into effect.
        - mysql -u root -p
        - `CREATE USER 'upuser'@'localhost' IDENTIFIED BY 'password';`
        - `GRANT ALL PRIVILEGES ON *.* TO 'upuser'@'localhost' WITH GRANT OPTION;`
        - `FLUSH PRIVILEGES;`

    - Allow 3306 port on server and allow remote login if you need it.

    - Airflow DB
        - `CREATE DATABASE airflow CHARACTER SET utf8 COLLATE utf8_unicode_ci;`
        - `CREATE USER 'airflow'@'localhost' identified by 'Up123pU';`
        - `GRANT ALL PRIVILEGES on * . * to 'airflow'@'localhost';`
        - `FLUSH PRIVILEGES;`

#### RabbitMQ
- Install
    - `sudo apt install rabbitmq-server`

- SetUp
    - `sudo rabbitmqctl add_user urbanpiper urbanpiper`
    - `sudo rabbitmqctl add_vhost uphost`
    - `sudo rabbitmqctl set_permissions -p uphost urbanpiper ".*" ".*" ".*"`  

- Setup rabbitmq-management and admin
    - `sudo rabbitmq-plugins enable rabbitmq_management`
    - `sudo rabbitmqctl add_user admin password`
    - `sudo rabbitmqctl set_user_tags admin administrator`
    - `sudo rabbitmqctl set_permissions -p / admin ".*" ".*" ".*"`
 
#### AWS Cli setup
- sudo apt install awscli
- aws configure # Add proper credentials

#### Airflow Configuration changes
- Source venv
- `pip install -r requirements.txt`
- If you are not setting ENV for creds then edit airflow.cfg
    - `vi ~/airflow/airflow.cfg`
        - `sql_alchemy_conn = mysql://airflow:airflow@localhost:3306/airflow`
        - `broker_url = amqp://urbanpiper:urbanpiper@localhost:5672/uphost`
- `airflow initdb` (If any issues fix it and do `airflow resetdb`)
- Ingest variables
    - Copy variables.example.json to variables.json
    - Change variable values accordingly
    - `airflow variable --import variables.json`

- Run application
    - `airflow webserver`
    - `airflow worker`
    - `airflow scheduler`

- Add authentication
    - in airflow.cfg
        - under [webserver]
            - authenticate = True
            - auth_backend = airflow.contrib.auth.backends.password_auth
    - cd /opt/urbanpiper/taskflow
    - source /opt/urbanpiper/taskflow/ENV.sh
    - Run the below python command
      ```
        import airflow
        from airflow import models, settings
        from airflow.contrib.auth.backends.password_auth import PasswordUser
        user = PasswordUser(models.User())
        user.username = 'new_user_name'
        user.email = 'new_user_email@example.com'
        user.password = 'set_the_password'
        session = settings.Session()
        session.add(user)
        session.commit()
        session.close()
        exit()
      ```
    - Admin user
      ```
      airflow users create \
        --username admin \
        --firstname Peter \
        --lastname Parker \
        --role Admin \
        --email spiderman@superhero.org
      ```
 
- Configure SSH Access of CH server from Airflow server
    - Don't forget open 22 port for Airflow server in AWS security group

- Add this on sudo crontab to clear system journal in both clickhouse and airflow server
    - @daily sudo journalctl --vacuum-files=4
