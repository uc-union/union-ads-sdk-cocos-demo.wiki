#1.Environment Configuration

>Note:   
>1. AdSdk Library requires SDK 11 or above.    
>2. AndroidStudio has become the official IDE，cocos2dx sdk also provides AndroidStudio project. The following configurations are all for AndroidStudio. 

##1.1 Get SDK Project 
Union Ads SDK and Demo are released and hosted on github in the format of github project. All JNI-related codes and C++ source code are open, so that developers can build native library based on different CPU architecture. 
 
  1.clone SDK Project

```
  git clone https://github.com/uc-union/union-ads-sdk-cocos-sdk.git
```

  2.Add SDK project to your project.      
  
Modify settings.gradle
```
  include ':libsdk'
  project(':libsdk').projectDir = new File(settingsDir, 'sdk/sdk')
```
Add sdk project dependency to the build.gradle of your project   

```
  compile project(':libsdk');
```

##1.2 Android.mk Configuration

C++ source codes of the SDK lies in the src-cpp directory under the SDK project, `public` folder contains the API interface files while `impl` folder contains the API implementation files. 

Add the following content to your Android.mk
```
########################     sdk config      #################
SDK_SRC_CPP_ROOT := $(LOCAL_PATH)/../../sdk/src-cpp

LOCAL_C_INCLUDES += $(SDK_SRC_CPP_ROOT)/public \
                    $(SDK_SRC_CPP_ROOT)/

LOCAL_SRC_FILES +=  $(SDK_SRC_CPP_ROOT)/impl/AdListenerProxy.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/AdRequest.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/AdSDK.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/Banner.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/Interstitial.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/NativeAd.cpp \
                    $(SDK_SRC_CPP_ROOT)/impl/JNICommon.cpp \
#------------------------------------------------------------
```
>Make sure your SDK_SRC_CPP_ROOT variable points to the direcotry corresponding with src-cpp in Union ads SDK.

Next, you can use `ndk-build` to build your native library and run your cocos2d program via Android Studio.
Please refer to our sample project for more details, [https://github.com/uc-union/union-ads-sdk-cocos-demo](https://github.com/uc-union/union-ads-sdk-cocos-demo)。

## Next Steps

- See [Mediation Guide](https://github.com/uc-union/union-ads-sdk-demo/wiki/Mediation-Guide) to know about how to integrate ad from Facebook and AdMob.

- Follow our guide on [[Initialize SDK]] to start sdk integration.


