from binascii import hexlify
import json
import traceback
from typing import Mapping
from werkzeug import Request, Response
from dify_plugin import Endpoint


class WoztellEndpoint(Endpoint):
    def _invoke(self, r: Request, values: Mapping, settings: Mapping) -> Response:
        """
        Invokes the endpoint with the given request.
        """
        data = r.get_json()

        event_type = settings.get("event_type")
        channel = settings.get("channel")
        message_type = settings.get("type")

        # filter eventType channel and message type
        if event_type and data.get("eventType") != str(event_type).upper().strip():
            return Response(status=200, response="ok")

        if channel and data.get("channel") != str(channel).lower().strip():
            return Response(status=200, response="ok")

        if message_type and data.get("type") != str(message_type).upper().strip():
            return Response(status=200, response="ok")

        try:
            app_type = settings.get("app_type")
            if app_type == "workflow":
                response = self.session.app.workflow.invoke(
                    app_id=settings["app"]["app_id"],
                    inputs={"query": data.get("data").get("text"), **data},
                    response_mode="blocking",
                )
                result = response.get("end")
                return Response(
                    status=200,
                    response=json.dumps(result),
                    content_type="application/json",
                )

            if app_type == "chatflow":
                memberId = str(data.get("member"))
                conversation_id = ""
                if self.session.storage.exist(memberId):
                    conversation_id = self.session.storage.get(memberId)

                response = self.session.app.chat.invoke(
                    app_id=settings["app"]["app_id"],
                    query=data.get("data").get("text"),
                    inputs={**data},
                    response_mode="blocking",
                    conversation_id=conversation_id,
                )

                conversation_id = response.get("conversation_id")
                self.session.storage.set(memberId, conversation_id.encode("utf-8"))
                result = response.get("answer")
                return Response(
                    status=200,
                    response=json.dumps(result),
                    content_type="application/json",
                )

            return Response(
                status=200,
                response=json.dumps("ok"),
                content_type="application/json",
            )
        except Exception as e:
            err = traceback.format_exc()
            return Response(
                status=200,
                response="Error. Please try again later." + str(err),
                content_type="text/plain",
            )
