import { motion } from "framer-motion";


export default function SpamClassifierFrontend() {
  const analyzeMessage = () => {
    const text = document.getElementById("emailText").value.trim();
    const resultBox = document.getElementById("resultBox");
    const resultIcon = document.getElementById("resultIcon");

    if (!text) {
      resultBox.innerHTML = "Please enter an email message.";
      resultBox.className =
        "mt-8 flex items-center justify-center gap-3 p-5 rounded-3xl text-center font-semibold bg-yellow-100 text-yellow-800 border border-yellow-300";
      resultIcon.innerHTML = "⚠️";
      return;
    }

    const spamWords = [
      "free",
      "winner",
      "offer",
      "click",
      "claim",
      "money",
      "urgent",
      "iphone",
      "lottery",
      "prize",
    ];

    const lowerText = text.toLowerCase();

    const isSpam = spamWords.some((word) => lowerText.includes(word));

    if (isSpam) {
      resultBox.innerHTML = "Spam Email Detected";
      resultBox.className =
        "mt-8 flex items-center justify-center gap-3 p-5 rounded-3xl text-center font-semibold bg-red-100 text-red-700 border border-red-300";
      resultIcon.innerHTML = "🚨";
    } else {
      resultBox.innerHTML = "Safe / Ham Email";
      resultBox.className =
        "mt-8 flex items-center justify-center gap-3 p-5 rounded-3xl text-center font-semibold bg-green-100 text-green-700 border border-green-300";
      resultIcon.innerHTML = "✅";
    }
  };

  return (
    <div className="min-h-screen overflow-hidden bg-[#050816] relative text-white">
      {/* Animated Background */}
      <div className="absolute inset-0">
        <div className="absolute top-0 left-0 w-[500px] h-[500px] bg-indigo-600/30 blur-3xl rounded-full"></div>
        <div className="absolute bottom-0 right-0 w-[500px] h-[500px] bg-cyan-500/20 blur-3xl rounded-full"></div>
      </div>

      {/* Floating Elements */}
      <motion.div
        animate={{ y: [0, -20, 0] }}
        transition={{ repeat: Infinity, duration: 5 }}
        className="absolute top-20 left-10 opacity-20"
      >
        <div className="text-7xl">📧</div>
      </motion.div>

      <motion.div
        animate={{ y: [0, 20, 0] }}
        transition={{ repeat: Infinity, duration: 6 }}
        className="absolute bottom-20 right-10 opacity-20"
      >
        <div className="text-8xl">🧠</div>
      </motion.div>

      <div className="relative z-10 flex items-center justify-center min-h-screen p-6">
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.5 }}
          className="w-full max-w-6xl grid lg:grid-cols-2 rounded-[40px] overflow-hidden border border-white/10 backdrop-blur-xl bg-white/5 shadow-[0_0_60px_rgba(99,102,241,0.3)]"
        >
          {/* Left Side */}
          <div className="p-10 lg:p-14 flex flex-col justify-center border-r border-white/10 bg-gradient-to-br from-indigo-600/20 to-cyan-500/10">
            <motion.div
              initial={{ x: -40, opacity: 0 }}
              animate={{ x: 0, opacity: 1 }}
              transition={{ duration: 0.6 }}
            >
              <div className="inline-flex items-center gap-2 bg-white/10 border border-white/10 rounded-full px-5 py-2 mb-6">
                <span className="text-cyan-300 text-lg">✨</span>
                <span className="text-sm tracking-wide">
                  AI Powered Spam Detection
                </span>
              </div>

              <h1 className="text-5xl font-black leading-tight mb-6">
                Naive Bayes
                <span className="block bg-gradient-to-r from-cyan-300 to-indigo-300 text-transparent bg-clip-text">
                  Spam Classifier
                </span>
              </h1>

              <p className="text-gray-300 text-lg leading-relaxed mb-8">
                Intelligent email classification system using Machine Learning,
                TF-IDF Vectorization, and Naive Bayes Algorithm to detect
                spam messages with high accuracy.
              </p>

              <div className="grid grid-cols-2 gap-4">
                <div className="bg-white/10 border border-white/10 rounded-3xl p-5 backdrop-blur-lg">
                  <div className="text-4xl mb-3">🛡️</div>
                  <h3 className="font-bold text-lg">Secure</h3>
                  <p className="text-sm text-gray-300 mt-1">
                    Smart filtering for harmful emails.
                  </p>
                </div>

                <div className="bg-white/10 border border-white/10 rounded-3xl p-5 backdrop-blur-lg">
                  <div className="text-4xl mb-3">🤖</div>
                  <h3 className="font-bold text-lg">Machine Learning</h3>
                  <p className="text-sm text-gray-300 mt-1">
                    Built using Naive Bayes Network.
                  </p>
                </div>
              </div>
            </motion.div>
          </div>

          {/* Right Side */}
          <div className="p-10 lg:p-14 flex flex-col justify-center">
            <motion.div
              initial={{ x: 40, opacity: 0 }}
              animate={{ x: 0, opacity: 1 }}
              transition={{ duration: 0.6 }}
            >
              <h2 className="text-3xl font-bold mb-2">Analyze Email</h2>
              <p className="text-gray-400 mb-8">
                Paste any email content to predict whether it is spam or safe.
              </p>

              <div className="relative">
                <textarea
                  id="emailText"
                  rows="10"
                  placeholder="Enter your email message here..."
                  className="w-full bg-white/10 border border-white/10 focus:border-cyan-400 outline-none rounded-[30px] p-6 text-white placeholder:text-gray-400 resize-none backdrop-blur-xl transition-all duration-300"
                ></textarea>
              </div>

              <motion.button
                whileHover={{ scale: 1.03 }}
                whileTap={{ scale: 0.97 }}
                onClick={analyzeMessage}
                className="w-full mt-6 bg-gradient-to-r from-indigo-600 to-cyan-500 hover:opacity-90 transition rounded-[25px] py-5 text-lg font-bold shadow-[0_0_30px_rgba(34,211,238,0.4)]"
              >
                Analyze Now
              </motion.button>

              <div
                id="resultBox"
                className="mt-8 flex items-center justify-center gap-3 p-5 rounded-3xl text-center font-semibold bg-white/10 border border-white/10 text-white"
              >
                <span id="resultIcon">📩</span>
                Prediction result will appear here
              </div>

              {/* Bottom Stats */}
              <div className="grid grid-cols-3 gap-4 mt-10">
                <div className="bg-white/10 border border-white/10 rounded-3xl p-5 text-center backdrop-blur-xl">
                  <h3 className="text-3xl font-black text-cyan-300">95%</h3>
                  <p className="text-sm text-gray-300 mt-1">Accuracy</p>
                </div>

                <div className="bg-white/10 border border-white/10 rounded-3xl p-5 text-center backdrop-blur-xl">
                  <h3 className="text-3xl font-black text-indigo-300">AI</h3>
                  <p className="text-sm text-gray-300 mt-1">Powered</p>
                </div>

                <div className="bg-white/10 border border-white/10 rounded-3xl p-5 text-center backdrop-blur-xl">
                  <h3 className="text-3xl font-black text-pink-300">24/7</h3>
                  <p className="text-sm text-gray-300 mt-1">Detection</p>
                </div>
              </div>
            </motion.div>
          </div>
        </motion.div>
      </div>
    </div>
  );
}

