from setuptools import setup, find_packages

setup(
    name="rpi_signage",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "flask",
        "flask-httpauth",
        "werkzeug",
        "watchdog"
    ],
    entry_points={
        "console_scripts": [
            "rpi-signage-player=rpi_signage.watcher:run_watcher",
            "rpi-signage-web=rpi_signage.web:run_web",
        ]
    },
)