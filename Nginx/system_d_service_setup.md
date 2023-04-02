## How to setup systemd service in Ubuntu with Nginx

### Step 1: Create a new systemd service file

To create a new systemd service file, you can use any text editor of your choice. In this example, we will use the nano editor. Open a terminal and type:
``` 
sudo nano /etc/systemd/system/mygoapp.service
```

This will open a new file in the nano editor where you can add your service configuration.

### Step 2: Add content to the service file

Copy and paste the following content into the file and modify the ExecStart and Environment variables as required.
```
[Unit]
Description=E-commerce REST API

[Service]
Type=simple
ExecStart=/path/to/your/go/executable
Environment=DB_HOST=<your-database-hostname>
Environment=DB_NAME=<your-database-name>
Environment=DB_USER=<your-database-user>
Environment=DB_PORT=<your-database-port>
Environment=DB_PASSWORD=<your-database-password>
WorkingDirectory=/path/to/your/go/executable

[Install]
WantedBy=multi-user.target
```

Replace the values inside the "< >" with the actual values for your environment.

### Step 3: Save and reload the service file

Once you've made the changes, save the file and exit the text editor. Then, reload the systemd daemon to make sure that it reads the new service file:
```
sudo systemctl daemon-reload
```
### Step 4: Start the service

Now you can start your new systemd service:
```
sudo systemctl start mygoapp
```
### Step 5: Check the status of the service

You can check the status of your service to see if it's running as expected:
```
sudo systemctl status mygoapp
```
This will display the current status of your service along with any relevant logs.

### Step 6: Enable automatic startup

To enable your service to start automatically at boot time, use the following command:
```
sudo systemctl enable mygoapp
```
This will create a symbolic link to your service file in the appropriate directory so that it starts automatically during system boot.

And that's it! You now have a systemd service set up for your Go application in Nginx.
