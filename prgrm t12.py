from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import emoji

def sentiment_scores(sentence):
    sid_obj = SentimentIntensityAnalyzer()
    sentiment_dict = sid_obj.polarity_scores(sentence)

    print("\nSentence:", sentence)
    if sentiment_dict['compound'] >= 0.05:
        print("Positive", emoji.emojize(":grinning_face_with_big_eyes:"))
    elif sentiment_dict['compound'] <= -0.05:
        print("Negative", emoji.emojize(":crying_face:"))
    else:
        print("Neutral", emoji.emojize(":zipper-mouth_face:"))
if __name__ == "__main__":

    print("\n1st Statement:")
    sentiment_scores("I won a one million lottery.")

    print("\n2nd Statement:")
    sentiment_scores("I am going for a party.")

    print("\n3rd Statement:")
    sentiment_scores("I just tricked my friend.")

    print("\n4th Statement:")
    sentiment_scores("Today is a beautiful day.")

    print("\n5th Statement:")
    sentiment_scores("I failed my exam.")

    print("\n6th Statement:")
    sentiment_scores("I got a new phone.")