// #2307 lab probe: what the Shell reports and what setup decides, in this environment.
#include "platform/gnome/GnomeExtensionSetup.h"
#include <QCoreApplication>
#include <QJsonArray>
#include <QJsonDocument>
#include <cstdio>
int main(int argc,char** argv){
 QCoreApplication app(argc,argv);
 const auto inputs=putgd::gnome::defaultSetupInputs();
 const auto view=inputs.shellExtensions();
 QJsonObject out;
 if(view)out["shellView"]=QJsonObject{{"mode",view->mode},{"userExtensionsEnabled",view->userExtensionsEnabled},{"enabled",QJsonArray::fromStringList(view->enabled)}};
 else out["shellView"]=QJsonValue::Null;
 out["gsettingsRead"]=inputs.gsettings({"get","org.gnome.shell","enabled-extensions"}).standardOutput.trimmed();
 out["runExtensionSetup"]=putgd::gnome::runExtensionSetup(inputs).toJson();
 std::printf("%s\n",QJsonDocument(out).toJson().constData());
}
