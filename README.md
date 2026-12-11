<div align="center" markdown="1">

<img src=".github/new-logo.svg" alt="thinkNXG Insights logo" height="80"/>
<h1>thinkNXG Insights</h1>

**Open Source Business Intelligence Tool**

</div>


<div align="center">
	<img src=".github/hero-image.png?v=6" alt="Hero Image" width="1402" />
</div>
<br />
<div align="center">
    <a href="https://thinknxg.com/insights">Website</a>
    -
    <a href="https://thinknxgcloud.com">thinkNXG Cloud</a>
    -
    <a href="https://discuss.thinknxg.com">Community Forum</a>
</div>

## thinkNXG Insights
thinkNXG Insights is a 100% open-source BI tool designed to make data analysis and reporting more accessible to technical as well as non-technical users.

<details>
<summary>Screenshots</summary>

![Query Builder](.github/query-builder.png)
![Query Builder](.github/join-editor.png)
![Chart Builder](.github/chart-builder.png)
</details>

### Motivation
Building custom apps and structured data is easy with the thinkNXG Framework. Getting information out of those apps used to mean writing SQL by hand. thinkNXG Insights makes building reports and dashboards on that data easy for everyone on the team.

### Key Features

- **Connect Multiple Sources**: You can integrate data from multiple databases, files and spreadsheets. Getting all your data into one place helps you analyse interconnected data.

- **Query Builder**: You can use the query builder to create queries without any SQL knowledge. The interface provides a step-by-step approach for building queries, allowing users to easily select tables, add joins, apply filters, perform calculations, and more.

- **Visualizations and Dashboards**: You can visualize the query results using a variety of charts and graphs. thinkNXG Insights also suggests the best chart for a given result set. You can create dashboards using a drag-and-drop interface and add filters on the dashboard to apply to the charts.

- **Database Support**: thinkNXG Insights supports MySQL, PostgreSQL, DuckDB, and BigQuery databases.


### Under the Hood

- [**thinkNXG Framework**](https://github.com/thinknxg/thinkNXG): A full-stack web application framework.

- [**Frappe UI**](https://github.com/frappe/frappe-ui): A Vue-based UI library, to provide a modern user interface.

- [**Ibis**](https://github.com/ibis-project/ibis): A powerful library to compose SQL queries with dataframe APIs.

- [**eCharts**](https://github.com/apache/echarts): An interactive charting and data visualization library.

## Production Setup

### Managed Hosting

[thinkNXG Cloud](https://thinknxgcloud.com) hosts thinkNXG applications for you. It takes care of installation, setup, upgrades, monitoring and maintenance of your deployments, and lets you manage several deployments from one dashboard.

### Self Hosting

Install thinkNXG Insights on a thinkNXG Framework bench (version-16):

```bash
bench get-app insights https://github.com/thinknxg/thinkNXG-Insights --branch develop
bench --site subdomain.domain.tld install-app insights
bench set-config -g server_script_enabled 1
```

Then open `https://subdomain.domain.tld/insights` and log in as Administrator.

## Development Setup

### Docker

You need Docker, docker-compose and git setup on your machine. Refer [Docker documentation](https://docs.docker.com/). After that, follow below steps:

1. Setup folder and download the required files
    ````
    mkdir thinknxg-insights
    cd thinknxg-insights

    # Download the docker-compose file
    wget -O docker-compose.yml https://raw.githubusercontent.com/thinknxg/thinkNXG-Insights/develop/docker/docker-compose.yml

    # Download the setup script
    wget -O init.sh https://raw.githubusercontent.com/thinknxg/thinkNXG-Insights/develop/docker/init.sh
    ````

2. Run the container and daemonize it
    ````
    docker compose up -d
    ````

3. The site [http://insights.localhost:8000/insights](http://insights.localhost:8000/insights) should now be available. The default credentials are:
   - Username: Administrator
   - Password: admin

4. If you need to stop the containers after use and persist the data
   ````
   docker compose stop
   ````

5. If you need to stop the containers cleanup entire setup after trying it out
   ````
   docker compose down
   ````
### Local

To setup the repository locally follow the steps mentioned below:

1. Set up a bench with the [thinkNXG Framework](https://github.com/thinknxg/thinkNXG) (`bench init --frappe-path https://github.com/thinknxg/thinkNXG --frappe-branch version-16 frappe-bench`) and start the server
    ```
    bench start
    ```

2. In a separate terminal window, cd into `frappe-bench` directory and run the following commands:
    ```sh
    bench get-app insights https://github.com/thinknxg/thinkNXG-Insights --branch develop
    bench new-site insights.test --install-app insights
    bench --site insights.test add-to-hosts
    bench --site insights.test browse --user Administrator
    ```

3. Now, open a new terminal session and cd into `frappe-bench/apps/insights`, and run the following commands:
    ```
    yarn
    yarn dev
    ```

4. Now, you can access the site on vite dev server at `http://insights.test:8080`

## Compatibility Matrix

| Insights Branch | thinkNXG Framework     | Node   | Python     |
|-----------------|------------------------|--------|------------|
| main            | version-15             | 18     | 3.10       |
| version-3       | version-15, version-16 | 18, 24 | 3.10, 3.14 |
| develop         | develop                | 24     | 3.14       |

## Learn and connect

- [thinkNXG Insights](https://thinknxg.com/insights)
- [Community Forum](https://discuss.thinknxg.com)
- [Support](https://thinknxg.com/thinkdesk)


<br>
<br>
<div align="center" style="padding-top: 0.75rem;">
    <a href="https://thinknxg.com" target="_blank">thinkNXG</a>
</div>
