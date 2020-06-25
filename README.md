**AIRFLOW setup guide**

**MySQL**

- Install mysql-server 
- Run the following commands

``` mysql
mysql> CREATE DATABASE airflow CHARACTER SET utf8 COLLATE utf8_unicode_ci;
mysql> create user 'airflow'@'localhost' identified by 'airflow';
mysql> grant all privileges on * . * to 'airflow'@'localhost';
mysql> flush privileges;
```

**RabbitMq**
```bash
sudo apt-get install rabbitmq-server
sudo systemctl start rabbitmq-server.service
sudo systemctl enable rabbitmq-server.service
```

You can check the status of RabbitMQ:

```rabbitmqctl status```

**Setup airflow**

- Install virtualenv and setup a virtual environment
- Install following python packages

```pip
pip install apache-airflow
pip install apache-airflow[celery]
pip install mysqlclient
```

*You may also need to install build-essential (apt-get install build-essential)*
*For mysqlclient you may need to install ( apt-get install libmysqlclient-dev )*

Run these commands

```
mkdir -p ~/airflow/dags/
vi ~/airflow/airflow.cfg
```

Change these parameters in the file

```
executor = CeleryExecutor
sql_alchemy_conn = mysql://airflow:airflow@localhost:3306/airflow
broker_url = amqp://guest:guest@localhost:5672/
```

Init the airflow db

```
airflow initdb
```
This will create a database in mysql called airflow. Never touch this database directly
Similarly when you want to reset the db thereby reset airflow.

```
airflow resetdb
```

Running Airflow

```
airflow webserver -hn 0.0.0.0 -D
airflow worker -D
airflow scheduler -D
```

*-D is for daemonizing the process and -hn stands for hostname*

