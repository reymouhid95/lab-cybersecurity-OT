FROM eclipse-mosquitto:2.0.21

RUN mkdir -p /service-logs && chmod 0777 /service-logs

COPY mosquitto.conf /mosquitto/config/mosquitto.conf
COPY mosquitto-secure.conf /mosquitto/config/mosquitto-secure.conf

EXPOSE 1883 8883

CMD ["mosquitto", "-c", "/mosquitto/config/mosquitto.conf"]
