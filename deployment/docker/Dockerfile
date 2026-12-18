
FROM odoo:19.0

USER root

# Install only the additional Python dependencies.
# The Odoo base image already provides its own PostgreSQL libraries.
COPY deployment/docker/requirements.txt /tmp/requirements.txt

RUN pip3 install --no-cache-dir --break-system-packages --ignore-installed typing-extensions -r /tmp/requirements.txt \
    && rm -f /tmp/requirements.txt

# Copy custom NEXUS ERP addons
COPY ./addons /mnt/extra-addons

RUN chown -R odoo:odoo /mnt/extra-addons

USER odoo
