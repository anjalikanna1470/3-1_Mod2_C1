package com.example.a3_1_mod2_c1

import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.nio.charset.StandardCharsets

data class ChatApiResponse(
    val success: Boolean,
    val response: String,
    val intent: String,
    val confidence: Double,
    val fallback: Boolean
)

object ApiClient {

    fun sendMessage(
        message: String,
        history: List<ChatMessage>
    ): ChatApiResponse {

        val url =
            URL("${ApiConfig.BACKEND_URL}api/chat")

        val connection =
            (url.openConnection() as HttpURLConnection).apply {

                requestMethod = "POST"

                connectTimeout = 10_000

                readTimeout = 30_000

                doOutput = true

                setRequestProperty(
                    "Content-Type",
                    "application/json"
                )

                setRequestProperty(
                    "Accept",
                    "application/json"
                )
            }

        try {

            val historyJson = JSONArray()

            history
                .takeLast(8)
                .forEach { messageItem ->

                    historyJson.put(
                        JSONObject().apply {

                            put(
                                "role",
                                if (messageItem.isUser)
                                    "user"
                                else
                                    "assistant"
                            )

                            put(
                                "content",
                                messageItem.content
                            )
                        }
                    )
                }

            val requestBody =
                JSONObject().apply {

                    put(
                        "message",
                        message
                    )

                    put(
                        "history",
                        historyJson
                    )
                }

            connection.outputStream.use { output ->

                output.write(
                    requestBody
                        .toString()
                        .toByteArray(
                            StandardCharsets.UTF_8
                        )
                )
            }

            val statusCode =
                connection.responseCode

            val stream =
                if (statusCode in 200..299) {
                    connection.inputStream
                } else {
                    connection.errorStream
                }

            val body =
                stream
                    ?.bufferedReader()
                    ?.use { it.readText() }
                    .orEmpty()

            if (body.isBlank()) {

                throw IllegalStateException(
                    "Backend returned an empty response."
                )
            }

            val json =
                JSONObject(body)

            if (!json.optBoolean(
                    "success",
                    false
                )
            ) {

                throw IllegalStateException(
                    json.optString(
                        "response",
                        json.optString(
                            "error",
                            "Request failed."
                        )
                    )
                )
            }

            return ChatApiResponse(

                success = true,

                response =
                    json.optString(
                        "response",
                        "No response received."
                    ),

                intent =
                    json.optString(
                        "intent",
                        "fallback"
                    ),

                confidence =
                    json.optDouble(
                        "confidence",
                        0.0
                    ),

                fallback =
                    json.optBoolean(
                        "fallback",
                        true
                    )
            )

        } finally {

            connection.disconnect()
        }
    }
}