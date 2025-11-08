import argparse
import os
import whisper

def transcribe_file(model, audio_path, output_txt, language="en", model_name="unknown"):
    """
    Transcribe an audio file using OpenAI Whisper and save the output to a text file.
    """
    print(f"\n🎧 Transcribing: {audio_path} using model '{model_name}' ...\n")

    # Run transcription
    try:
        result = model.transcribe(audio_path, language=language)
        text = result["text"]

        # Save transcript
        os.makedirs(os.path.dirname(output_txt), exist_ok=True)
        with open(output_txt, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"✅ Transcription completed successfully!")
        print(f"📄 Output saved to: {output_txt}\n")

    except Exception as e:
        print(f"❌ Error during transcription: {str(e)}")


def main():
    """
    Command-line interface for Whisper transcription.
    """
    parser = argparse.ArgumentParser(description="Speech-to-Text using OpenAI Whisper")
    parser.add_argument("--input", type=str, required=True, help="Path to input audio file")
    parser.add_argument("--model", type=str, default="tiny.en", help="Whisper model name (tiny, base, small, medium, large)")
    parser.add_argument("--language", type=str, default="en", help="Language spoken in the audio")
    parser.add_argument("--output", type=str, help="Path to save transcript (optional)")

    args = parser.parse_args()

    # Validate input
    audio_path = args.input
    if not os.path.exists(audio_path):
        print(f"❌ Error: Audio file not found at {audio_path}")
        return

    # Load model
    print(f"🔍 Loading Whisper model '{args.model}' ...")
    model = whisper.load_model(args.model)

    # Set output path (default = data/transcripts/)
    if args.output:
        output_txt = args.output
    else:
        filename = os.path.splitext(os.path.basename(audio_path))[0] + ".txt"
        output_txt = os.path.join("data", "transcripts", filename)

    # Transcribe file
    transcribe_file(model, audio_path, output_txt, language=args.language, model_name=args.model)


if __name__ == "__main__":
    main()
