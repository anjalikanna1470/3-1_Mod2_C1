package com.example.a3_1_mod2_c1

import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.TextView
import androidx.recyclerview.widget.RecyclerView

class ChatAdapter(
    private val messages: MutableList<ChatMessage>
) : RecyclerView.Adapter<ChatAdapter.MessageViewHolder>() {

    override fun getItemViewType(
        position: Int
    ): Int {

        return if (
            messages[position].isUser
        ) {
            VIEW_USER
        } else {
            VIEW_ASSISTANT
        }
    }

    override fun onCreateViewHolder(
        parent: ViewGroup,
        viewType: Int
    ): MessageViewHolder {

        val layout =
            if (viewType == VIEW_USER) {
                R.layout.item_message_user
            } else {
                R.layout.item_message_assistant
            }

        val view =
            LayoutInflater
                .from(parent.context)
                .inflate(
                    layout,
                    parent,
                    false
                )

        return MessageViewHolder(view)
    }

    override fun onBindViewHolder(
        holder: MessageViewHolder,
        position: Int
    ) {

        holder.messageText.text =
            messages[position].content
    }

    override fun getItemCount(): Int =
        messages.size

    fun addMessage(
        message: ChatMessage
    ) {

        messages.add(message)

        notifyItemInserted(
            messages.lastIndex
        )
    }

    class MessageViewHolder(
        view: View
    ) : RecyclerView.ViewHolder(view) {

        val messageText: TextView =
            view.findViewById(
                R.id.messageText
            )
    }

    companion object {

        private const val VIEW_USER = 1

        private const val VIEW_ASSISTANT = 2
    }
}